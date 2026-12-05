"""Regression and negative controls for Invariant."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts/install.py"
CHECKER = ROOT / "scripts/check.py"
METADATA = """---
id: TEST-DOC-001
title: Test document
status: active
revision: 1
scope: tests
---

# Test document
"""


class InvariantTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)

    def run_script(self, script, *arguments):
        return subprocess.run(
            [sys.executable, str(script), *map(str, arguments)],
            capture_output=True,
            text=True,
            check=False,
        )

    def write(self, relative, content):
        path = self.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def check(self):
        return self.run_script(CHECKER, "--root", self.project)

    def test_install_dry_run_and_idempotence(self):
        first = self.run_script(INSTALLER, self.project, "--profile", "python", "--dry-run")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(list(self.project.iterdir()), [])
        for _ in range(2):
            result = self.run_script(INSTALLER, self.project, "--profile", "python")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.project / "ruff.toml").is_file())
        self.assertEqual(self.check().returncode, 0)

    def test_snapshot_scope_is_distinct_from_project_policy(self):
        self.write("LegacyModule.c", "/* existing project convention */")
        missing = self.run_script(CHECKER, "--root", self.project, "--snapshot-only")
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("missing installation manifest", missing.stderr)
        installed = self.run_script(INSTALLER, self.project)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        args = (self.project / ".invariant/check.py", "--root", self.project, "--snapshot-only")
        snapshot = self.run_script(*args)
        self.assertEqual(snapshot.returncode, 0, snapshot.stderr)
        self.assertEqual(snapshot.stdout.strip(), "PASS: installation snapshot")
        self.assertIn("LegacyModule.c", self.check().stderr)
        self.write(".agents/skills/recursive-why/SKILL.md", "changed")
        drift = self.run_script(*args)
        self.assertNotEqual(drift.returncode, 0)
        self.assertIn("managed file differs", drift.stderr)

    def test_repository_identity(self):
        for readme in ("README.md", "README.ko.md"):
            content = (ROOT / readme).read_text(encoding="utf-8")
            self.assertEqual(content.splitlines()[0], "# Invariant")
            self.assertIn("[English](README.md)", content)
            self.assertIn("[한국어](README.ko.md)", content)
            self.assertIn("](assets/document-graph.png)", content)
            self.assertLess(
                content.index("](assets/document-graph.png)"),
                content.index(
                    "## "
                    + ("Engineering workflow" if readme == "README.md" else "엔지니어링 워크플로")
                ),
            )
        for standard in sorted((ROOT / "standards").glob("*.md")):
            order = int(standard.name.split("-", 1)[0])
            self.assertEqual(standard.read_text().splitlines()[1], f"id: INV-STD-{order:03d}")
        # Intentionally retain legacy tokens only in this negative-control assertion.
        legacy_tokens = (".engineering/", '".engineering"', "EH-STD-", "engineering-harness")
        paths = [ROOT / name for name in ("README.md", "README.ko.md", "AGENTS.md", "CLAUDE.md")]
        for folder in ("adapters", "profiles", "scripts", "skills", "standards", "templates"):
            paths.extend(
                path
                for path in (ROOT / folder).rglob("*")
                if path.is_file() and "__pycache__" not in path.parts
            )
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                content = path.read_text(encoding="utf-8")
                for token in legacy_tokens:
                    self.assertNotIn(token, content)

    def test_recursive_why_is_cross_stage(self):
        for entry in ("AGENTS.md", "adapters/codex/AGENTS.md"):
            self.assertIn("`recursive-why` throughout", (ROOT / entry).read_text())
        skills = {path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertTrue({"recursive-why", "escape-deadlock"} <= skills)
        for name in skills - {"recursive-why", "escape-deadlock"}:
            manifest = ROOT / "skills" / name / "SKILL.md"
            self.assertIn("`recursive-why`", manifest.read_text())
        review = (ROOT / "skills/recursive-why/SKILL.md").read_text()
        self.assertIn("After five completed rounds", review)
        self.assertIn("invoke `escape-deadlock`", review)
        escape = (ROOT / "skills/escape-deadlock/SKILL.md").read_text()
        self.assertIn("do not invoke it recursively", escape)
        for language, readme in (("en", "README.md"), ("ko", "README.ko.md")):
            content = (ROOT / readme).read_text()
            diagram = (ROOT / f"assets/engineering-workflow-{language}.svg").read_text()
            for name in skills:
                with self.subTest(language=language, skill=name):
                    self.assertIn(name, content)
                    self.assertIn(name, diagram)

    def test_installed_contract(self):
        result = self.run_script(
            INSTALLER, self.project, "--profile", "python", "--profile", "c-cpp"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for standard in (ROOT / "standards").glob("*.md"):
            installed = self.project / ".invariant/standards" / standard.name
            self.assertEqual(installed.read_bytes(), standard.read_bytes())
        for adapter, entry_point in (("codex", "AGENTS.md"), ("claude", "CLAUDE.md")):
            self.assertEqual(
                (self.project / entry_point).read_bytes(),
                (ROOT / "adapters" / adapter / entry_point).read_bytes(),
            )
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            for adapter in (".agents", ".claude"):
                installed = self.project / adapter / "skills" / skill.parent.name / "SKILL.md"
                self.assertEqual(installed.read_bytes(), skill.read_bytes())
                self.assertIn(".invariant/standards/", installed.read_text(encoding="utf-8"))
        for profile in ("common", "python", "c-cpp"):
            for config in (ROOT / "profiles" / profile).iterdir():
                self.assertEqual((self.project / config.name).read_bytes(), config.read_bytes())
        checker = self.project / ".invariant/check.py"
        self.assertEqual(checker.read_bytes(), CHECKER.read_bytes())
        generator = self.project / ".invariant/generate_document_index.py"
        self.assertEqual(
            generator.read_bytes(), (ROOT / "scripts/generate_document_index.py").read_bytes()
        )
        result = self.run_script(generator, "--root", self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.project / ".index.json").is_file())
        result = subprocess.run(
            [sys.executable, str(checker)],
            cwd=self.project,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_installed_standard_missing_or_renamed_identity(self):
        result = self.run_script(INSTALLER, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        for source in sorted((ROOT / "standards").glob("*.md")):
            with self.subTest(standard=source.name):
                standard = self.project / ".invariant/standards" / source.name
                content = standard.read_text(encoding="utf-8")
                expected_id = content.splitlines()[1].removeprefix("id: ")
                standard.write_text(content.replace(expected_id, "OTHER-STD-001"), encoding="utf-8")
                self.assertIn(f"expected document ID {expected_id}", self.check().stderr)
                standard.unlink()
                self.assertIn("missing required Invariant standard", self.check().stderr)
                standard.write_text(content, encoding="utf-8")

    def test_conflict_prevents_all_writes(self):
        self.write("AGENTS.md", "Existing instructions")
        result = self.run_script(INSTALLER, self.project)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.project / "AGENTS.md").read_text(), "Existing instructions")
        self.assertEqual(len(list(self.project.iterdir())), 1)

    def test_valid_numbered_document(self):
        self.write("docs/01-design/01-architecture.md", METADATA)
        self.assertEqual(self.check().returncode, 0)

    def test_invalid_document_detected(self):
        self.write("docs/design/architecture.md", "# Missing metadata")
        result = self.check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing metadata", result.stderr)
        self.assertIn("NN-lower-kebab-case", result.stderr)

    def test_duplicate_id_and_order_detected(self):
        for name in ("01-first.md", "01-second.md"):
            self.write(f"docs/01-design/{name}", METADATA)
        result = self.check()
        self.assertIn("duplicate ID", result.stderr)
        self.assertIn("duplicate sibling order", result.stderr)

    def test_broken_link_detected(self):
        self.write("README.md", "[Missing](missing.md)\n")
        result = self.check()
        self.assertIn("invalid local link", result.stderr)

    def test_skill_copy_drift_detected(self):
        result = self.run_script(INSTALLER, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.write(".claude/skills/audit-quality/SKILL.md", "broken")
        self.assertIn("skill copies differ", self.check().stderr)

    def test_matching_skill_copies_cannot_omit_required_skill(self):
        result = self.run_script(INSTALLER, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        for skill in ("audit-quality", "recursive-why", "escape-deadlock"):
            for adapter in (".agents", ".claude"):
                manifest = self.project / adapter / "skills" / skill / "SKILL.md"
                manifest.unlink()
                manifest.parent.rmdir()
            result = self.check()
            self.assertNotEqual(result.returncode, 0)
            for adapter in (".agents", ".claude"):
                self.assertIn(
                    f"{adapter}/skills/{skill}/SKILL.md: missing required Invariant skill",
                    result.stderr,
                )
            result = self.run_script(INSTALLER, self.project)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(self.check().returncode, 0)

    def test_installed_snapshot_detects_tampering_and_missing_tools(self):
        result = self.run_script(INSTALLER, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        paths = (
            "AGENTS.md",
            "CLAUDE.md",
            ".invariant/generate_document_index.py",
            ".agents/skills/recursive-why/SKILL.md",
            ".claude/skills/recursive-why/SKILL.md",
        )
        for relative in paths:
            path = self.project / relative
            original = path.read_bytes()
            path.write_bytes(original + b"\n")
            self.assertIn(f"{relative}: managed file differs", self.check().stderr)
            path.unlink()
            self.assertIn(f"{relative}: missing managed file", self.check().stderr)
            path.write_bytes(original)
        self.assertEqual(self.check().returncode, 0)
        for adapter in (".agents", ".claude"):
            path = self.project / adapter / "skills/recursive-why/SKILL.md"
            path.write_text(
                "---\nname: recursive-why\ndescription: Placeholder\n---\n# Recursive why\n"
            )
        self.assertIn("managed file differs", self.check().stderr)

    def test_platform_specific_skill_is_allowed(self):
        result = self.run_script(INSTALLER, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.write(
            ".claude/skills/platform-only/SKILL.md",
            "---\nname: platform-only\ndescription: Platform-specific skill\n---\n# Platform only\n",
        )
        self.assertEqual(self.check().returncode, 0)

    def test_approved_omissions_preserve_project_settings(self):
        self.write("AGENTS.md", "# Project agent instructions\n")
        self.write("pyproject.toml", "[tool.ruff]\nline-length = 88\n")
        args = ("--profile", "python", "--omit", "AGENTS.md", "--omit", "ruff.toml")
        result = self.run_script(INSTALLER, self.project, *args, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.project / ".invariant").exists())
        result = self.run_script(INSTALLER, self.project, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.project / "ruff.toml").exists())
        self.assertEqual((self.project / "AGENTS.md").read_text(), "# Project agent instructions\n")
        self.assertEqual(self.check().returncode, 0)
        self.assertTrue((self.project / ".invariant/templates/adoption.md").exists())
        self.assertTrue((self.project / ".invariant/templates/review_log.md").exists())
        result = self.run_script(INSTALLER, self.project, "--omit", ".invariant/check.py")
        self.assertIn("Invalid --omit", result.stderr)

    def test_source_naming_outside_fixed_roots(self):
        self.write("modules/BadName.py", "pass\n")
        self.assertIn("lower_snake_case", self.check().stderr)

    def test_invalid_source_names_and_explicit_exception(self):
        self.write("src/BadName.c", "int main(void) { return 0; }")
        self.assertIn("lower_snake_case", self.check().stderr)
        self.write(
            ".invariant/exceptions.json",
            '[{"path":"src/BadName.c","reason":"External ABI filename"}]',
        )
        self.assertEqual(self.check().returncode, 0)

    def test_existing_ruff_configuration_not_shadowed(self):
        self.write("pyproject.toml", "[tool.ruff]\nline-length = 88\n")
        result = self.run_script(INSTALLER, self.project, "--profile", "python")
        self.assertIn("CONFLICT pyproject.toml", result.stderr)
        self.assertFalse((self.project / "ruff.toml").exists())

    def test_symlink_escape_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            (self.project / ".invariant").symlink_to(outside, target_is_directory=True)
            result = self.run_script(INSTALLER, self.project)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(list(Path(outside).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
