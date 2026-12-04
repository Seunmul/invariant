---
name: verify-change
description: Plan and execute applicable software quality gates, regression and negative-control tests, and report verification evidence.
---

# Verify change

Read INV-STD-001, INV-STD-006 and applicable acceptance criteria under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.
Use `recursive-why` for material decisions and unresolved claims.

1. Map claims to checks, build targets and test environments; identify uncovered requirements.
   Keep the storyline from requirement through stimulus and observation to verdict.
2. Run policy checks, lint, builds and tests as applicable; capture exit status.
   If a document index exists, verify it with the index generator's `--check`;
   include `--render` for a committed graph image.
3. Exercise normal, boundary and failure conditions; use negative controls and isolate test state.
   Distinguish simulation from target evidence.
4. Record tool versions, revision, configuration, inputs and results.
5. Report pass, fail, not run, blocked and not applicable separately.
6. Do not claim correctness, worst-case execution time (WCET), safety or compliance beyond evidence.
