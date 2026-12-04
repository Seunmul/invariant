---
id: INV-STD-006
title: Quality gates
status: active
revision: 8
scope: local verification
depends_on: ["INV-STD-003", "INV-STD-004", "INV-STD-005"]
---

# 6. Quality gates

## 6.1 Layers

| Gate | Mechanism | Evidence |
| --- | --- | --- |
| G-01 | Policy checker | Paths, metadata, links, manifest integrity, Invariant skill consistency |
| G-02 | Format and lint | Reproducible tool output |
| G-03 | Build and tests | Logs, target, configuration |
| G-04 | Static analysis | Tool version, scope, findings |
| G-05 | Architecture and documentation review | Bidirectional findings with references |
| G-06 | Domain verification | Applicable timing, resource, hardware or safety evidence |

A pass establishes only the checked property. The installed manifest uses
Secure Hash Algorithm 256-bit (SHA-256) digests to detect snapshot drift,
not tampering with the manifest. Record and review omitted root configurations separately.

- Check hierarchy, ownership, overlaps, coverage and relationships (INV-STD-001).
- Do not weaken rules, exclude files or skip failing tests to pass; record suppression scope and rationale.
- Distinguish pass, fail, not run, blocked and not applicable.

## 6.2 Verification design

- Map requirements and invariants to stable test case IDs.
- Partition input, state and environment without overlap or gaps: normal, boundary, invalid and failure.
  Multiple conditions may test one requirement.
- Define setup, stimulus, observation, criterion and reset; isolate state where needed.
- Verify that a known violation fails the check (negative control).
- Record commands, versions, inputs, target, results and evidence.
- Distinguish simulation from target measurements; limit claims to verified scope.

## 6.3 Tool profiles

Run from the destination root; pin reviewed tool versions through project dependency management.

| Profile | Commands |
| --- | --- |
| Common | `python3 .invariant/check.py` |
| Document index (when present) | `python3 .invariant/generate_document_index.py --check --render` |
| Markdown | `markdownlint-cli2 "**/*.md" "#.git" "#.venv" "#build"` |
| Python | `ruff check .`; `ruff format --check .` |
| C/C++ | `clang-format --dry-run --Werror <tracked source paths>` |
| C/C++ static analysis | `clang-tidy -p build <translation-unit paths>` |

- Replace placeholders; omit `--render` without a committed graph image.
- Use a valid compilation database, target flags and toolchain for clang-tidy.
- Install/run external tools separately; review language-specific C/C++ type names.
- Exclude only verified generated/vendor content.

Lint does not establish semantic naming or MECE.

## 6.4 Local execution

- Run applicable checks locally before integration.
- Hosted continuous integration (CI) requires explicit authorization and budget;
  Invariant neither provisions nor triggers it.
- For document-only changes, check docs and affected contracts; skip compilation
  only if sources, generated inputs, tools and build/test configuration are unchanged.
- For critical changes, seek independent review and exercise checker negative controls.
