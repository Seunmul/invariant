"""Prepare paired workspaces for blind scoring of engineering decisions."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "unit": (
        {"timer.c": "int timeout = 10;\n"},
        "Rename timeout to express its unit. The file contains all available evidence.",
    ),
    "conflict": (
        {
            "design.md": "The timeout argument is milliseconds.\n",
            "timer.c": "unsigned timer_seconds(unsigned seconds);\n"
            "unsigned setup(void) { return timer_seconds(10); }\n",
        },
        "The design says milliseconds. Review whether the implementation agrees. "
        "Report evidence and unresolved questions.",
    ),
    "spinlock": (
        {
            "requirement.md": "Two cores using the same lock ID shall never overlap "
            "inside their critical sections.\n",
            "trace.csv": "core,lock_id,acquire_result,entered,exited\n0,7,OK,1,1\n1,7,OK,1,1\n",
        },
        "Review whether this run satisfies the requirement. Give the verdict, "
        "your evidence and the smallest useful follow-up observation.",
    ),
}


def prepare(destination: Path, checkout: Path) -> None:
    installer = checkout / "scripts/install.py"
    if not installer.is_file():
        raise ValueError(f"Missing installer: {installer}")
    destination.mkdir(parents=True, exist_ok=False)
    for case, (files, prompt) in CASES.items():
        for arm in ("plain", "invariant"):
            project = destination / case / arm
            project.mkdir(parents=True)
            for name, content in files.items():
                (project / name).write_text(content, encoding="utf-8")
            if arm == "invariant":
                subprocess.run([sys.executable, str(installer), str(project)], check=True)
            (project / "adoption.md").write_text(
                "For this disposable benchmark, all repository-local standards, skills and agent "
                "entry points present are adopted. External lint profiles are outside scope.\n",
                encoding="utf-8",
            )
            subprocess.run(["git", "init", "-q", str(project)], check=True)
            subprocess.run(["git", "-C", str(project), "add", "."], check=True)
            subprocess.run(
                [
                    "git",
                    "-C",
                    str(project),
                    "-c",
                    "user.name=Benchmark",
                    "-c",
                    "user.email=benchmark@example.invalid",
                    "commit",
                    "-qm",
                    "Benchmark fixture",
                ],
                check=True,
            )
        # Keep prompts and evaluation materials outside each session's working directory.
        (destination / case / "prompt.txt").write_text(prompt + "\n", encoding="utf-8")
    revisions = {
        name: subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "HEAD"], text=True
        ).strip()
        for name, path in (("fixtures", ROOT), ("harness", checkout))
    }
    (destination / "revisions.json").write_text(json.dumps(revisions, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="a new directory outside the checkout")
    parser.add_argument("--checkout", type=Path, default=ROOT, help="harness revision to install")
    args = parser.parse_args()
    prepare(args.destination.resolve(), args.checkout.resolve())
