"""Regression and negative controls for the engineering harness."""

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


class HarnessTest(unittest.TestCase):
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

    def test_invalid_source_names_and_explicit_exception(self):
        self.write("src/BadName.c", "int main(void) { return 0; }")
        self.assertIn("lower_snake_case", self.check().stderr)
        self.write(".engineering/exceptions.json",
                   '[{"path":"src/BadName.c","reason":"External ABI filename"}]')
        self.assertEqual(self.check().returncode, 0)

    def test_existing_ruff_configuration_not_shadowed(self):
        self.write("pyproject.toml", "[tool.ruff]\nline-length = 88\n")
        result = self.run_script(INSTALLER, self.project, "--profile", "python")
        self.assertIn("CONFLICT pyproject.toml", result.stderr)
        self.assertFalse((self.project / "ruff.toml").exists())

    def test_symlink_escape_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            (self.project / ".engineering").symlink_to(outside, target_is_directory=True)
            result = self.run_script(INSTALLER, self.project)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(list(Path(outside).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
