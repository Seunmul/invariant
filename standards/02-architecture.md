---
id: INV-STD-002
title: Architecture and repository structure
status: active
revision: 2
scope: all projects
---

# 2. Architecture and repository structure

## 2.1 Design contract

Define the system boundary, responsibility of each component, exposed interfaces,
dependency direction, entry points and deployment/runtime context. Describe
control flow and data flow separately where they differ. Document invariants
and failure behavior. For systems software, identify execution context,
concurrency, lifetime, ownership, memory/resource limits and timing assumptions
where relevant. Distinguish guarantees from assumptions and measured properties.

## 2.2 Repository structure

Directories MUST group by stable responsibility or explicitly documented layer.
A top-level README MUST identify the product, build/test commands and entry points.
Use `src/`, `include/`, `tests/`, `docs/`, `scripts/` and `ci/` only when
the corresponding responsibility exists. Keep build outputs separate from sources.
Use no mandatory layered template: one CLI does not justify an application layer.
Avoid generic buckets such as `misc`, `utils` or `common` without a defined boundary.

Dependencies MUST follow the architecture contract. Keep platform-specific
implementation behind explicit interfaces only when a real boundary requires it.
Generated sources MUST have an identified generator and source of truth.

## 2.3 Change alignment

Before changing component placement, interface or runtime behavior, inspect the
current design and identify affected implementation, tests, diagrams and docs.
Update the affected representations together. Do not silently rename interfaces
or restructure unrelated components. Audit both directions: design-to-code and
code-to-design. A directory tree is evidence of organization, not proof of
runtime dependencies.
