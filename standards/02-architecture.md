---
id: INV-STD-002
title: Architecture and repository structure
status: active
revision: 5
scope: all projects
depends_on: ["INV-STD-001"]
---

# 2. Architecture and repository structure

## 2.1 Design contract

Define the following design contracts:

| Aspect | Required information |
| --- | --- |
| System boundary | Scope, deployment and runtime context |
| Components | Responsibilities, exposed interfaces and entry points |
| Requirements | Stable identifiers, verifiable behavior and design allocation |
| Dependencies | Direction and permitted dependencies |
| Flows | Control flow and data flow, separately when they differ |
| Behavior | Invariants (properties that must remain true) and failure behavior |
| Systems software | Execution context, concurrency, lifetime, ownership, memory/resource limits and timing assumptions where relevant |

Distinguish guarantees from assumptions and measured properties.

## 2.2 Repository structure

- Decompose components and directories by stable responsibility or documented
  layer; apply the hierarchy and completeness tests of INV-STD-001.
- Map each responsibility to one owner and cover the declared system scope.
  Distinguish containment from control, data flow and dependency relationships.
- The root README MUST identify the product, entry points and build, run
  and test commands that apply.
- Map each executable entry point to its purpose, invocation and actual path.
- For layered architectures, show higher-level consumers above lower-level
  providers; identify interface boundaries and permitted dependency direction.
- Create `src/`, `include/`, `tests/`, `docs/`, `scripts/` or `ci/` only
  for an actual responsibility; separate build outputs from source.
- Avoid mandatory layers and undefined buckets such as `misc`, `utils` or `common`.
- Dependencies MUST follow the architecture contract.
- Isolate platform-specific implementation only at real interface boundaries.
- Generated sources MUST identify their generator and source of truth.

## 2.3 Change alignment

For changes to component placement, interfaces or runtime behavior:

1. Inspect the current design and identify affected code, tests, diagrams and docs.
2. Update affected representations together; do not silently rename interfaces
   or restructure unrelated components.
3. Audit design-to-code and code-to-design alignment.

A directory tree shows organization, not proof of runtime dependencies.
