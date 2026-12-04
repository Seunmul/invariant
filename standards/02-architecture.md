---
id: INV-STD-002
title: Architecture and repository structure
status: active
revision: 7
scope: all projects
depends_on: ["INV-STD-001"]
---

# 2. Architecture and repository structure

## 2.1 Design contract

| Aspect | Required information |
| --- | --- |
| Boundary | Scope, deployment and runtime context |
| Requirements | Stable identifiers, verifiable behavior and allocation |
| Components | Responsibilities, interfaces and entry points |
| Dependencies | Direction and permitted relationships |
| Flows | Control and data flow, separately when distinct |
| Behavior | Invariants (properties that remain true) and failure behavior |
| Systems software | Applicable execution context, concurrency, lifetime, ownership, resource limits and timing assumptions |

Distinguish guarantees, assumptions and measurements.

## 2.2 Repository structure

- Decompose responsibilities and assign owners under INV-STD-001.
- The root README MUST identify the product, entry points and applicable build,
  run and test commands. Map entry points to actual paths, purpose and invocation.
- For layered designs, place consumers above providers; identify interfaces
  and permitted dependencies. Separate containment from runtime relationships.
- Create directories only for real responsibilities; separate source and build outputs.
  Avoid undefined buckets such as `misc`, `utils` and `common`.
- Enforce dependency contracts; isolate platform code at actual interfaces.
- Identify generated source, its generator and authoritative input.

## 2.3 Change alignment

For placement, interface or behavior changes:

1. Inspect current design; identify affected code, tests, diagrams and documents.
2. Update representations together; avoid silent interface renames and unrelated restructuring.
3. Audit design-to-code and code-to-design alignment.

Directory organization alone does not prove runtime dependencies.
