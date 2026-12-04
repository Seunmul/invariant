---
name: design-system
description: Design or revise software architecture, interfaces, component boundaries, and repository structure.
---

# Design system

Read INV-STD-001, INV-STD-002 and relevant project contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.
Use `recursive-why` for material decisions and unresolved claims.

1. Establish identified requirements, scope, invariants, constraints and acceptance criteria.
2. Inspect the design, tree, interfaces, build and runtime entry points.
3. Decompose the scope into non-overlapping, complete responsibilities; define ownership and dependency rules.
4. Define responsibilities, flows, ownership, execution context, failure behavior and resources where applicable.
5. Map requirements to components, actual entry points, paths and verification;
   make the purpose-to-behavior storyline traceable.
6. State tradeoffs and unresolved assumptions. Do not implement design-only requests.
