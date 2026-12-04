---
id: INV-STD-006
title: Quality gates
status: active
revision: 6
scope: local verification
depends_on: ["INV-STD-003", "INV-STD-004", "INV-STD-005"]
---

# 6. Quality gates

## 6.1 Layers

| Gate | Mechanism | Evidence |
| --- | --- | --- |
| G-01 | Built-in repository policy checker | Source/document paths, metadata, links, installation-manifest integrity and Invariant skill-copy consistency |
| G-02 | Formatter and language lint | Reproducible tool output |
| G-03 | Build and tests | Logs, target, configuration |
| G-04 | Static analysis | Tool version, scope, findings |
| G-05 | Architecture and documentation review | Bidirectional findings with file references |
| G-06 | Domain verification | Timing, resource, hardware or safety evidence when required |

A passed gate establishes only the property it checks.

The installed manifest records Secure Hash Algorithm 256-bit (SHA-256)
digests of the installed files and explicitly omitted root configurations.
It detects drift relative to the installation snapshot, not tampering with
the manifest itself. Review omitted configurations separately.

- Review hierarchy and completeness under INV-STD-001: check ownership
  overlaps, missing scope coverage and unexplained relationships.
- Map requirements to verification coverage; distinct tests may exercise
  the same requirement with different conditions.
- Never weaken rules, exclude files or skip failing tests simply to pass.
- Record justified suppressions and their scope.
- Report failed, not run, blocked and not applicable separately from passed.

## 6.2 Verification design

- Derive test cases from requirements and invariants; assign stable case IDs.
- Partition applicable input, state and environment conditions without gaps
  or duplicate cases. Include normal, boundary, invalid and failure conditions.
- Define test setup, stimulus, expected observation, pass/fail criterion and
  reset procedure; isolate test state when required.
- Check that a known violation fails the test (negative control).
- Record executable commands, tool versions, inputs, target, results and evidence.
- Distinguish simulated evidence from target measurements; do not infer
  guarantees outside the verified scope.

## 6.3 Tool profiles

Run from the destination project root. Pin reviewed tool versions through its
dependency-management system.

| Profile | Commands |
| --- | --- |
| Common | `python3 .invariant/check.py` |
| Document index (when present) | `python3 .invariant/generate_document_index.py --check --render` |
| Markdown | `markdownlint-cli2 "**/*.md" "#.git" "#.venv" "#build"` |
| Python | `ruff check .`; `ruff format --check .` |
| C/C++ | `clang-format --dry-run --Werror <tracked source paths>` |
| C/C++ static analysis | `clang-tidy -p build <translation-unit paths>` |

- Replace placeholders with actual paths. Omit `--render` if no graph image is committed;
  Graphviz is required to verify image bytes.
- For clang-tidy, use a valid compilation database, target flags and toolchain.
- Install and run external tools separately; Invariant does not automate them.
- Review C/C++ type names where language conventions differ.
- Exclude only verified generated/vendor content.

A naming linter cannot infer semantics or establish MECE coverage.

## 6.4 Local execution

- Run applicable checks locally before integration.
- Add hosted automation only with explicit authorization and a cost budget.
  Invariant does not provision or trigger hosted continuous integration (CI).
- For documentation-only changes, check documents and affected contracts; skip
  compilation only if relevant sources, generated inputs, tools and build/test
  configuration are unchanged.
- For critical changes, seek independent review and exercise negative controls
  against the checker.
