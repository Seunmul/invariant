"""Check Invariant repository policy without third-party dependencies.

The Markdown scan supports local inline links outside fenced code, not the full
Markdown grammar. The metadata check validates a deliberately small YAML subset:
one scalar per line for each required field. Use Markdown lint for syntax/style.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ORDERED_NAME = re.compile(r"(?P<order>\d{2})-[a-z0-9]+(?:-[a-z0-9]+)*")
SOURCE_NAME = re.compile(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*")
SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx", ".py"}
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
INLINE_LINK = re.compile(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
REQUIRED_FIELDS = {"id", "title", "status", "revision", "scope"}
REQUIRED_STANDARDS = (
    "01-principles.md",
    "02-architecture.md",
    "03-coding.md",
    "04-documentation.md",
    "05-artifacts-and-change-control.md",
    "06-quality-gates.md",
    "07-agent-collaboration.md",
)
REQUIRED_SKILLS = (
    "audit-quality",
    "design-system",
    "escape-deadlock",
    "implement-change",
    "maintain-docs",
    "recursive-why",
    "verify-change",
)
SKIP_DIRS = {".git", ".venv", "build", "__pycache__", "node_modules", ".invariant"}


def markdown_files(root: Path) -> list[Path]:
    return [
        path
        for path in sorted(root.rglob("*.md"))
        if not path.is_symlink() and not (set(path.relative_to(root).parts[:-1]) & SKIP_DIRS)
    ]


def load_exceptions(root: Path) -> set[str]:
    config = root / ".invariant/exceptions.json"
    if not config.exists():
        return set()
    entries = json.loads(config.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("exceptions.json must contain a list")
    exceptions = set()
    for entry in entries:
        path = entry["path"]
        if (
            not isinstance(path, str)
            or not path
            or Path(path).is_absolute()
            or ".." in Path(path).parts
        ):
            raise ValueError("Exception requires an exact relative path")
        if not isinstance(entry["reason"], str) or not entry["reason"].strip():
            raise ValueError(f"Missing exception rationale: {path}")
        exceptions.add(path)
    return exceptions


def read_metadata(content: str) -> dict[str, str]:
    if not content.startswith("---\n"):
        return {}
    end = content.find("\n---", 4)
    if end < 0:
        return {}
    fields = {}
    for line in content[4:end].splitlines():
        key, separator, value = line.partition(":")
        if separator and key.strip():
            fields[key.strip()] = value.strip().strip("'\"")
    return fields


def check_metadata(path: Path, root: Path, ids: dict[str, Path], errors: list[str]) -> None:
    relative = path.relative_to(root)
    fields = read_metadata(path.read_text(encoding="utf-8"))
    missing = sorted(field for field in REQUIRED_FIELDS if not fields.get(field))
    if missing:
        errors.append(f"{relative}: missing metadata: {', '.join(missing)}")
        return
    if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)+", fields["id"]):
        errors.append(f"{relative}: invalid stable document ID")
    if fields["status"] not in {"draft", "active", "deprecated"}:
        errors.append(f"{relative}: invalid status")
    if not re.fullmatch(r"[1-9]\d*", fields["revision"]):
        errors.append(f"{relative}: revision must be a positive integer")
    if fields["id"] in ids:
        errors.append(f"{relative}: duplicate ID also used by {ids[fields['id']]}")
    else:
        ids[fields["id"]] = relative


def check_links(path: Path, root: Path, errors: list[str]) -> None:
    fenced = False
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if fenced:
            continue
        for match in INLINE_LINK.finditer(line):
            target = urlsplit(match.group(1).strip("<>"))
            if target.scheme or target.netloc or not target.path or target.path.startswith("/"):
                continue
            link = (path.parent / unquote(target.path)).resolve()
            if not link.is_relative_to(root) or not link.exists():
                errors.append(
                    f"{path.relative_to(root)}:{line_number}: invalid local link {target.path}"
                )


def check_skill_directories(skill_root: Path, root: Path, errors: list[str]) -> None:
    if not skill_root.is_dir():
        return
    for directory in sorted(skill_root.iterdir()):
        if not directory.is_dir():
            continue
        manifest = directory / "SKILL.md"
        relative = directory.relative_to(root)
        if not manifest.is_file():
            errors.append(f"{relative}: missing SKILL.md")
            continue
        fields = read_metadata(manifest.read_text(encoding="utf-8"))
        name = fields.get("name", "")
        if not SKILL_NAME.fullmatch(name) or len(name) > 64 or name != directory.name:
            errors.append(f"{relative}: invalid skill name")
        if not fields.get("description") or len(fields["description"]) > 1024:
            errors.append(f"{relative}: invalid skill description")


def skill_files(directory: Path) -> dict[Path, bytes]:
    return {
        path.relative_to(directory): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file()
    }


def check(root: Path) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    ids: dict[str, Path] = {}
    orders: dict[tuple[Path, str], Path] = {}
    try:
        exceptions = load_exceptions(root)
    except (OSError, ValueError, KeyError, TypeError) as error:
        return [f"Invalid exceptions configuration: {error}"]
    for source_dir in ("src", "include", "tests", "scripts"):
        for path in (root / source_dir).rglob("*"):
            relative = path.relative_to(root)
            if not path.is_file() or path.suffix not in SOURCE_SUFFIXES:
                continue
            if relative.as_posix() in exceptions or set(relative.parts) & SKIP_DIRS:
                continue
            for part in relative.parts[1:-1]:
                if not SOURCE_NAME.fullmatch(part):
                    errors.append(f"{relative}: invalid source directory name {part}")
            if path.stem != "__init__" and not SOURCE_NAME.fullmatch(path.stem):
                errors.append(f"{relative}: expected lower_snake_case source filename")
    for path in markdown_files(root):
        relative = path.relative_to(root)
        if relative.as_posix() in exceptions:
            continue
        check_links(path, root, errors)
        if relative.parts[0] not in {"docs", "standards"} or path.name == "README.md":
            continue
        for component in [*list(relative.parents)[:-2], relative]:
            if component == relative:
                name = component.stem
            else:
                name = component.name
            match = ORDERED_NAME.fullmatch(name)
            if not match:
                errors.append(f"{component}: expected NN-lower-kebab-case")
                continue
            key = (component.parent, match.group("order"))
            previous = orders.setdefault(key, component)
            if previous != component:
                errors.append(f"{component}: duplicate sibling order with {previous}")
        check_metadata(path, root, ids, errors)
    for path in (root / ".invariant/standards").glob("*.md"):
        check_metadata(path, root, ids, errors)
        check_links(path, root, errors)
    for directory in ("skills", ".agents/skills", ".claude/skills"):
        check_skill_directories(root / directory, root, errors)
    if (root / ".invariant/check.py").is_file():
        for order, name in enumerate(REQUIRED_STANDARDS, start=1):
            standard = root / ".invariant/standards" / name
            if not standard.is_file():
                errors.append(f"{standard.relative_to(root)}: missing required Invariant standard")
                continue
            expected_id = f"INV-STD-{order:03d}"
            fields = read_metadata(standard.read_text(encoding="utf-8"))
            if fields.get("id") != expected_id:
                errors.append(f"{standard.relative_to(root)}: expected document ID {expected_id}")
        codex = root / ".agents/skills"
        claude = root / ".claude/skills"
        if (
            not codex.is_dir()
            or not claude.is_dir()
            or not skill_files(codex)
            or skill_files(codex) != skill_files(claude)
        ):
            errors.append("Installed Codex and Claude skill copies differ or are missing")
        for skill_root in (codex, claude):
            for name in REQUIRED_SKILLS:
                manifest = skill_root / name / "SKILL.md"
                if not manifest.is_file():
                    errors.append(f"{manifest.relative_to(root)}: missing required Invariant skill")
        if not (root / "AGENTS.md").is_file() or not (root / "CLAUDE.md").is_file():
            errors.append("Missing agent entry point")
    return sorted(set(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    arguments = parser.parse_args()
    errors = check(arguments.root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("PASS: repository policy checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
