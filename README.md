# Invariant

[English](README.md) | [한국어](README.ko.md)

**AI can write the code. You should still understand the system.**

Invariant is an engineering harness (a set of rules, workflows and checks) for
Codex and Claude Code, artificial intelligence (AI) coding assistants. It keeps
architecture, source code, names, documentation and verification evidence
consistent across changes, with particular attention to systems and embedded
software.

## Why Invariant?

A passing build does not guarantee that the software is understandable or
that its design documentation is accurate. Invariant helps agents follow the
same engineering discipline as their human collaborators.

| Capability | Outcome |
| --- | --- |
| Shared engineering standards | Predictable architecture, naming and documentation |
| Agent skills | Recursive questioning, design, implementation, review and verification |
| Lint (automated code and document checks) and format profiles | Consistent Markdown, Python and C/C++ conventions |
| Local policy checks | Detect structural drift without hosted continuous integration (CI) |

Invariant requires every engineering output to have a clear hierarchy and
be MECE (Mutually Exclusive, Collectively Exhaustive): disjoint responsibilities
that cover their declared scope, with shared concerns linked rather than duplicated.
Every output must also have a clear engineering storyline: a logical progression
from purpose and prerequisites through reasoning or operation to outcome.

## Engineering standards and relationships

![Document dependency graph](assets/document-graph.png)

An arrow connects a prerequisite document to its dependent document, not a parent to a child. The front
matter (metadata at the top of a document) field
`depends_on` contains prerequisite document IDs.
The [document index](.index.json) and [graph source](assets/document-graph.dot)
are generated from these declarations.

1. [Principles](standards/01-principles.md)
2. [Architecture and repository structure](standards/02-architecture.md)
3. [Naming and coding](standards/03-coding.md)
4. [Documentation](standards/04-documentation.md)
5. [Artifacts and change control](standards/05-artifacts-and-change-control.md)
6. [Quality gates](standards/06-quality-gates.md)
7. [Agent collaboration](standards/07-agent-collaboration.md)

## Engineering workflow

Acceptance criteria are observable conditions for accepting a change.

![Invariant engineering workflow](assets/engineering-workflow-en.png)

[Editable source](assets/engineering-workflow-en.svg)

Run applicable stages in order. If checks or review find gaps, resume at the
affected stage and repeat verification. A verified change is not release
authorization.

`recursive-why` applies at every stage: inspect evidence, question material
assumptions recursively, record decisions, and reopen only affected branches.
After five completed question rounds (or earlier on stagnation),
`escape-deadlock` automatically challenges the current reasoning from a
different perspective. The agent tracks the counter; no runtime scheduler
is provided.

| Skill | Output |
| --- | --- |
| [`recursive-why`](skills/recursive-why/SKILL.md) | Confirmed decisions, rationale and unresolved gaps (all stages) |
| [`escape-deadlock`](skills/escape-deadlock/SKILL.md) | Alternative perspective, counterexample and review disposition |
| `design-system` | Requirements, component contracts and acceptance criteria |
| `implement-change` | Scoped code and test changes |
| `maintain-docs` | Aligned documents, diagrams and index |
| `verify-change` | Reproducible test evidence |
| `audit-quality` | Top-down and bottom-up findings |

## Use cases

| Scenario | How Invariant helps |
| --- | --- |
| Start a new project | Define component boundaries, entry points and naming conventions before implementation. |
| Refactor existing software | Limit the scope; preserve behavior and align interfaces, tests and documentation. |
| Develop embedded software | Review resource ownership, concurrency, timing assumptions and failure paths. |
| Review an AI-generated change | Trace requirements to code and tests, then reconstruct behavior from the code. |
| Maintain engineering documents | Apply stable identifiers, structured content and consistent architecture diagrams. |

For example, renaming a parameter from `timeout` to `timeout_ms` (milliseconds) requires
confirming its unit, updating affected callers and documentation, and verifying
unchanged behavior. A meaningful rename is an engineering change, not just
a style correction.

Example agent request:

> Use recursive-why and audit-quality to challenge whether the architecture, code and tests agree.
> Report evidence and unresolved gaps; do not change unrelated files.

## Adoption

Agree how each standard, skill, tool profile and agent entry point applies
before installation or enforcement. Use the
[adoption plan](templates/adoption.md): adopt, adapt or omit per element.
Installation alone is not consent; no convention automatically takes precedence.

## Quick start

Prerequisites: Git, Python 3.10+, and an existing target project directory.
The following example creates an empty temporary project for a safe trial.

```sh
git clone https://github.com/Seunmul/invariant.git
cd invariant
project_dir="$(mktemp -d)"
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp --dry-run
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp
cd "$project_dir"
python3 .invariant/check.py
```

Expected result: `PASS: repository policy checks`. For a real project, set
`project_dir` to its existing directory.

Select only the required language profiles; the common profile is included.
Review the source revision and dry run. The installer never overwrites existing
files. Resolve conflicts or migrate earlier snapshots manually.

From the Invariant checkout root, after user approval, preserve a custom entry point or
profile by explicitly omitting the corresponding root file. For example:

```sh
python3 scripts/install.py "$project_dir" --profile python --omit AGENTS.md --omit ruff.toml --dry-run
```

Review the plan, then remove `--dry-run` to install. Integrate the approved
guidance from `.invariant/agent-instructions.md` into the existing entry point
if agreed. Review omitted configurations separately. The manifest checks
installed files against their snapshot; intentional changes require an
explicitly reviewed migration, not silently updating checksums.

Start a new Codex or Claude Code session in the destination project. The installed
instructions and skills supply shared guidance; external lint tools are installed
and run separately.

## What's inside?

| Path | Purpose |
| --- | --- |
| `assets/` | Workflow and document graph sources and rendered images |
| `standards/` | Engineering rules and conventions |
| `skills/` | Seven portable agent skills (five stage-specific, two cross-stage) |
| `profiles/` | Markdown, Python and C/C++ lint settings |
| `adapters/` | Codex and Claude Code entry points |
| `templates/` | Adoption, architecture, review log and pull request templates |
| `scripts/` | Installer, policy checker and document index generator |
| `tests/` | Regression and negative-control tests |

Installed policy lives under `.invariant/`; skills are copied to
`.agents/skills/` and `.claude/skills/`. Canonical names are **Invariant**
(product), `invariant` (repository), and `INV-STD-NNN` (standard identifiers, or IDs).

## Verify Invariant itself

| Scope | Command |
| --- | --- |
| Checkout | `python3 scripts/check.py` |
| Regression | `python3 -m unittest discover -s tests -v` |
| Document index and graph | `python3 scripts/generate_document_index.py --check --render` |
| Installed project | `python3 .invariant/check.py` |

From the checkout root, with Ruff, markdownlint-cli2 and Graphviz installed:

```sh
ruff check --config profiles/python/ruff.toml scripts tests
ruff format --check --config profiles/python/ruff.toml scripts tests
markdownlint-cli2 --config profiles/common/.markdownlint-cli2.yaml "**/*.md" "#.git" "#.venv" "#build"
```

All commands must exit with status 0. See [asset rendering](assets/README.md)
for reproducing the diagrams.
See [quality gates](standards/06-quality-gates.md) for coverage and limitations.
Checks run locally; no hosted CI workflows are shipped.

After editing document metadata, regenerate and verify locally:

```sh
python3 scripts/generate_document_index.py --render
python3 scripts/generate_document_index.py --check --render
```

Regenerate and commit the files after changes; GitHub does not render them on demand.
Graphviz renders the image; omit `--render` for JSON (JavaScript Object Notation)
and DOT (Graphviz graph source) only. Installed projects use
`python3 .invariant/generate_document_index.py`.

## Compatibility references

- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)

Independent engineering baseline, not certification. No private project data,
credentials or organization-specific specifications are included.
