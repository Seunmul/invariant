"""Install Invariant without overwriting existing project files."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


def collect_files(profiles: list[str]) -> dict[Path, Path]:
    """Map each installation destination to its canonical source."""
    files = {
        Path("AGENTS.md"): SOURCE / "adapters/codex/AGENTS.md",
        Path("CLAUDE.md"): SOURCE / "adapters/claude/CLAUDE.md",
        Path(".invariant/agent-instructions.md"): SOURCE / "adapters/codex/AGENTS.md",
        Path(".invariant/check.py"): SOURCE / "scripts/check.py",
        Path(".invariant/generate_document_index.py"): SOURCE
        / "scripts/generate_document_index.py",
    }
    for source in sorted((SOURCE / "standards").glob("*.md")):
        files[Path(".invariant/standards") / source.name] = source
    for source in sorted((SOURCE / "skills").rglob("*")):
        if source.is_file():
            relative = source.relative_to(SOURCE / "skills")
            for adapter in (".agents", ".claude"):
                files[Path(adapter) / "skills" / relative] = source
    for source in sorted((SOURCE / "templates").glob("*.md")):
        files[Path(".invariant/templates") / source.name] = source
    for profile in sorted({"common", *profiles}):
        for source in sorted((SOURCE / "profiles" / profile).iterdir()):
            if source.is_file():
                destination = Path(source.name)
                if destination in files:
                    raise ValueError(f"Duplicate destination: {destination}")
                files[destination] = source
    return files


def install(destination: Path, profiles: list[str], dry_run: bool, omissions: list[str]) -> int:
    """Preflight all files before writing any; reject symlink destinations."""
    if not destination.is_dir():
        print("Target must be an existing project directory.", file=sys.stderr)
        return 1
    destination = destination.resolve()
    sources = collect_files(profiles)
    # Only project-owned entry points and tool configurations may be omitted.
    allowed = {path.as_posix() for path in sources if len(path.parts) == 1}
    if invalid := set(omissions) - allowed:
        print(f"Invalid --omit destination: {', '.join(sorted(invalid))}", file=sys.stderr)
        return 1
    files = {
        path: source.read_bytes()
        for path, source in sources.items()
        if path.as_posix() not in omissions
    }
    manifest = {
        "schema_version": 1,
        "files": {
            path.as_posix(): hashlib.sha256(content).hexdigest()
            for path, content in sorted(files.items())
        },
        "omitted": sorted(set(omissions)),
    }
    files[Path(".invariant/manifest.json")] = (json.dumps(manifest, indent=2) + "\n").encode()
    conflicts = []
    pending = []
    for relative, content in files.items():
        target = destination / relative
        for part in [target, *target.parents]:
            if part == destination:
                break
            if part.is_symlink() or (part != target and part.exists() and not part.is_dir()):
                conflicts.append(relative)
                break
        else:
            conflicts.append(relative)
        if relative in conflicts:
            continue
        if target.exists():
            if not target.is_file() or target.read_bytes() != content:
                conflicts.append(relative)
        else:
            pending.append((relative, content))

    # Recognize project-native settings that would otherwise be shadowed.
    if "python" in profiles and Path("ruff.toml") in files:
        if (destination / ".ruff.toml").exists():
            conflicts.append(Path(".ruff.toml"))
        pyproject = destination / "pyproject.toml"
        if pyproject.is_file() and "[tool.ruff" in pyproject.read_text(encoding="utf-8"):
            conflicts.append(Path("pyproject.toml"))
    if conflicts:
        for relative in sorted(set(conflicts)):
            print(f"CONFLICT {relative}", file=sys.stderr)
        print("No files written. Reconcile existing configuration explicitly.", file=sys.stderr)
        return 1

    created = []
    try:
        for relative, content in pending:
            print(f"{'PLAN' if dry_run else 'ADD'} {relative}")
            if not dry_run:
                target = destination / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as stream:
                    created.append(target)
                    stream.write(content)
    except OSError as error:
        for target in reversed(created):
            target.unlink()
        print(f"Installation failed; new files rolled back: {error}", file=sys.stderr)
        return 1
    for relative in sorted(set(omissions)):
        print(f"OMIT {relative}: use the approved project configuration")
    print(f"{len(pending)} new, {len(files) - len(pending)} identical files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--profile", action="append", choices=["python", "c-cpp"], default=[])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--omit",
        action="append",
        default=[],
        metavar="ROOT_FILE",
        help="omit an explicitly approved project-owned entry point or profile file",
    )
    arguments = parser.parse_args()
    return install(arguments.project, arguments.profile, arguments.dry_run, arguments.omit)


if __name__ == "__main__":
    raise SystemExit(main())
