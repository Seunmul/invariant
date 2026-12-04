# Invariant

[English](README.md) | [한국어](README.ko.md)

**AI can write the code. You should still understand the system.**

Invariant is an engineering harness (rules, workflows and checks) for AI
(artificial intelligence) coding assistants, Codex and Claude Code.
It helps keep architecture, code, naming, documents and evidence aligned,
particularly in systems and embedded software.

Invariant grew out of the maintainer’s systems software reviews. A typical question is
whether two cores that both acquired a spinlock actually excluded each other. Answering it
means tracing the requirement down to the test, then reading the trace back to see what
it proves. Each project chooses which parts of this working style to adopt.
For a small change, a focused check and its result in the reply can be the entire workflow.

## Why Invariant?

| Capability | Outcome |
| --- | --- |
| Shared engineering standards | Predictable architecture, naming and documentation |
| Agent skills | Recursive questioning, design, implementation, review and verification |
| Lint (automated code and document checks) and format profiles | Consistent Markdown, Python and C/C++ conventions |
| Local policy checks | Detect structural drift without hosted continuous integration (CI) |

A passing build does not prove design consistency. Invariant requires MECE
(Mutually Exclusive, Collectively Exhaustive) hierarchy and a clear storyline:
disjoint, complete responsibilities and logical progression from purpose to outcome.

## Engineering standards and relationships

![Document dependency graph](assets/document-graph.png)

Arrows denote prerequisite-to-dependent relationships, not hierarchy.
Front matter (document metadata) declares prerequisite identifiers (IDs) in
`depends_on`; the [index](.index.json) and [graph](assets/document-graph.dot) derive from it.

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

Run agreed stages in order; revisit affected stages on gaps. Verification is not release approval.

`recursive-why` questions decisions across stages. Automatically invoke `escape-deadlock`
after five completed rounds or on stagnation to change perspective.
The agent tracks rounds; no runtime scheduler is provided.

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

Example: rename `timeout` to `timeout_ms` only after confirming milliseconds,
then update callers and docs and verify unchanged behavior.

Example agent request:

> Use recursive-why and audit-quality to challenge whether the architecture, code and tests agree.
> Report evidence and unresolved gaps; do not change unrelated files.

## Adoption

Before installation or enforcement, use the [adoption plan](templates/adoption.md)
to agree with the user on each standard, skill, profile and entry point: adopt, adapt or omit. Installation is not consent;
no convention automatically prevails.

## Quick start

Prerequisites: Git, Python 3.10+, and a target directory. Trial in an empty project:

```sh
git clone https://github.com/Seunmul/invariant.git
cd invariant
project_dir="$(mktemp -d)"
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp --dry-run
python3 scripts/install.py "$project_dir" --profile python --profile c-cpp
cd "$project_dir"
python3 .invariant/check.py
```

Expected: `PASS: repository policy checks`. For real projects, set
`project_dir` to the existing path; select agreed profiles (common included).
Review revision and dry run; installation never overwrites files.

From the checkout root, omit user-approved custom configurations:

```sh
python3 scripts/install.py "$project_dir" --profile python --omit AGENTS.md --omit ruff.toml --dry-run
```

After review, remove `--dry-run`. Integrate agreed guidance from
`.invariant/agent-instructions.md`; review omissions separately. Resolve conflicts
and migrate snapshots explicitly, without silently changing checksums.
Start a new Codex or Claude Code session in the destination. Install/run external lint separately.

For an existing project, verify the installed files before evaluating project conventions:

```sh
python3 .invariant/check.py --snapshot-only
```

Run from the destination root. Expect `PASS: installation snapshot`. Run the default check
when its project rules are in scope. To evaluate agent decisions in a fresh session,
use the [behavior scenarios](tests/agent_behavior.md). Compare verdict accuracy and token
use against published skills with the [benchmark](tests/agent_behavior.md#compare-individual-skills).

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

Installed policy: `.invariant/`; skills: `.agents/skills/`, `.claude/skills/`.
Names: **Invariant** (product), `invariant` (repository), `INV-STD-NNN` (standard ID).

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

Expected: exit status 0. See [quality gates](standards/06-quality-gates.md)
for limits and [asset rendering](assets/README.md) to regenerate and commit
diagrams after metadata changes. GitHub does not render on demand.
Omit `--render` for index (JSON, JavaScript Object Notation) and DOT (Graphviz source)
only; installed projects use `python3 .invariant/generate_document_index.py`.
No hosted CI workflows are shipped.

## Compatibility references

- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Agent Skills specification](https://agentskills.io/specification)

Independent engineering baseline, not certification. No private project data,
credentials or organization-specific specifications are included.
