---
name: implement-change
description: Implement or refactor software while preserving architectural integrity, naming, coding conventions, and verification.
---

# Implement change

Read INV-STD-001, INV-STD-003, INV-STD-006 and affected contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.
Use `recursive-why` for material decisions and unresolved claims.

1. Inspect existing changes and identify affected interfaces, code, tests, docs and artifacts.
2. Set observable acceptance criteria; reproduce a defect before fixing it.
3. Make the smallest coherent change; preserve responsibility boundaries, semantic names and the local language profile.
4. Review lifetime, concurrency, failure paths and resource constraints as applicable.
   Confirm that the execution storyline is evident from entry points and control flow.
5. Align affected representations; regenerate affected outputs from their sources and run applicable gates.
6. Report evidence, results, assumptions and limitations.
