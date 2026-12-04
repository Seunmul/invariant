---
id: INV-STD-006
title: Quality gates
status: active
revision: 2
scope: local verification
---

# 6. Quality gates

## 6.1 Layers

| Gate | Mechanism | Evidence |
| --- | --- | --- |
| G-01 | Built-in repository policy checker | Source/document paths, metadata, links, required installed standards, skill-copy consistency |
| G-02 | Formatter and language lint | Reproducible tool output |
| G-03 | Build and tests | Logs, target, configuration |
| G-04 | Static analysis | Tool version, scope, findings |
| G-05 | Architecture and documentation review | Bidirectional findings with file references |
| G-06 | Domain verification | Timing, resource, hardware or safety evidence when required |

A passed gate establishes only the property it checks. Do not weaken a rule,
exclude a file or skip a failing test merely to pass a quality gate. Record justified
suppressions and their scope. Report not run, blocked and not applicable
separately from passed.

## 6.2 Tool profiles

Run from the destination project root. Install reviewed versions of the tools
through the project's dependency-management system; pin versions for repeatable local verification.

| Profile | Commands |
| --- | --- |
| Common | `python3 .invariant/check.py` |
| Markdown | `markdownlint-cli2 "**/*.md" "#.git" "#.venv" "#build"` |
| Python | `ruff check .`; `ruff format --check .` |
| C/C++ | `clang-format --dry-run --Werror <tracked source paths>` |
| C/C++ static analysis | `clang-tidy -p build <translation-unit paths>` |

Replace placeholders with actual paths; create a valid compilation database for
clang-tidy and use the target's flags and toolchain. External tools are not
installed or executed automatically by Invariant. The shared C/C++ profile deliberately leaves type naming to review where C and
C++ conventions differ. Configure exclusions only for verified generated/vendor
content. A naming linter cannot infer semantics.

## 6.3 Local execution

Run applicable checks locally before integrating changes. Invariant does not
provision or trigger hosted CI. Do not add hosted automation without explicit
project authorization and a cost budget.

For documentation-only changes, run documentation checks and review affected
contracts; skip compilation only when relevant source, generated inputs,
tooling and build/test configuration are unchanged. For critical changes,
seek independent review and use negative controls to verify the checker itself.
