# Invariant

Engineering discipline for AI-native software development.

Human-readable. Architecturally consistent. Machine-enforceable.

Invariant is a repository-local engineering harness for AI-assisted software
development, with a particular emphasis on systems and embedded software. It
treats names, source code, architecture, documentation, generated artifacts and
engineering processes as different representations of the same system.

## Quick start

Python 3.10+ is required for the dependency-free installer and policy checks.
From this checkout:

```sh
python3 scripts/install.py /path/to/project --profile python --profile c-cpp --dry-run
python3 scripts/install.py /path/to/project --profile python --profile c-cpp
cd /path/to/project
python3 .invariant/check.py
```

Select only the language profiles used by the project. The common profile is always
included. Review the dry run before installation. Existing different files are
never overwritten; resolve conflicts manually, then retry. Install from a reviewed
commit or release, **not** from an unreviewed moving branch.

The install places shared policy in `.invariant/`, a short root `AGENTS.md` and
`CLAUDE.md`, and equivalent skills in `.agents/skills/` and `.claude/skills/`.
Start a new agent session in the destination repository. Do not install all of
Invariant as one giant skill.

Use **Invariant** as the product name, `invariant` as the repository identifier,
`.invariant/` as the installed policy directory, and `INV-STD-NNN` as the
standard document ID format. Skill names describe their workflow and remain
identical between agents. Earlier development snapshots require a reviewed
manual migration; installation never overwrites existing project files.

## Structure

| Path | Responsibility |
| --- | --- |
| `standards/` | Normative standards and conventions |
| `skills/` | Canonical portable agent workflows |
| `profiles/` | Tool-specific lint and formatting configuration |
| `adapters/` | Minimal agent-specific entry points |
| `templates/` | Project-level design and quality gate examples |
| `scripts/` | Installation and deterministic policy checks |
| `tests/` | Positive and negative controls |

## Verification

Run `python3 -m unittest discover -s tests -v` for Invariant regression tests.
Run `python3 scripts/check.py` from this repository for built-in checks.
The regression suite also checks Invariant's own identity, installed paths, and
agent instruction consistency.
In an installed project, run `python3 .invariant/check.py` from its root.
The checkout keeps distributable lint configurations under `profiles/`; select
those configurations explicitly when linting the checkout itself.

No hosted CI workflows are installed or shipped; run all checks locally by default.

The built-in checker validates source file paths in conventional source folders,
engineering document identity, paths, supported local Markdown
links, required installed standards, and installed skill-copy consistency. It does not establish functional
correctness, architecture semantics, safety compliance or timing guarantees.
External tools are separate: see [quality gates](standards/06-quality-gates.md).
Run and record the applicable checks; never report a skipped tool as passed.

## Standards

1. [Principles](standards/01-principles.md)
2. [Architecture and repository structure](standards/02-architecture.md)
3. [Naming and coding](standards/03-coding.md)
4. [Documentation](standards/04-documentation.md)
5. [Artifacts and change control](standards/05-artifacts-and-change-control.md)
6. [Quality gates](standards/06-quality-gates.md)
7. [Agent collaboration](standards/07-agent-collaboration.md)

## Compatibility references

- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)

This is an independent engineering baseline, not a certification framework.
No organization-specific source, credentials, hardware specification or private
project data are included.
