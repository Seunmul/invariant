"""Install Invariant without overwriting existing project files."""

import argparse
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]


def collect_files(profiles: list[str]) -> dict[Path, Path]:
    """Map each installation destination to its canonical source."""
    files = {
        Path("AGENTS.md"): SOURCE / "adapters/codex/AGENTS.md",
        Path("CLAUDE.md"): SOURCE / "adapters/claude/CLAUDE.md",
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
    for profile in sorted({"common", *profiles}):
        for source in sorted((SOURCE / "profiles" / profile).iterdir()):
            if source.is_file():
                destination = Path(source.name)
                if destination in files:
                    raise ValueError(f"Duplicate destination: {destination}")
                files[destination] = source
    return files


def install(destination: Path, profiles: list[str], dry_run: bool) -> int:
    """Preflight all files before writing any; reject symlink destinations."""
    if not destination.is_dir():
        print("Target must be an existing project directory.", file=sys.stderr)
        return 1
    destination = destination.resolve()
    files = collect_files(profiles)
    conflicts = []
    pending = []
    for relative, source in files.items():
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
            if not target.is_file() or target.read_bytes() != source.read_bytes():
                conflicts.append(relative)
        else:
            pending.append((relative, source))

    # Recognize project-native settings that would otherwise be shadowed.
    if "python" in profiles:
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
        for relative, source in pending:
            print(f"{'PLAN' if dry_run else 'ADD'} {relative}")
            if not dry_run:
                target = destination / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as stream:
                    created.append(target)
                    stream.write(source.read_bytes())
    except OSError as error:
        for target in reversed(created):
            target.unlink()
        print(f"Installation failed; new files rolled back: {error}", file=sys.stderr)
        return 1
    print(f"{len(pending)} new, {len(files) - len(pending)} identical files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--profile", action="append", choices=["python", "c-cpp"], default=[])
    parser.add_argument("--dry-run", action="store_true")
    arguments = parser.parse_args()
    return install(arguments.project, arguments.profile, arguments.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
