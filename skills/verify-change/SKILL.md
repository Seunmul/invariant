---
name: verify-change
description: Plan and execute applicable software quality gates, regression and negative-control tests, and report verification evidence.
---

# Verify change

Read the relevant project standards under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow repository-specific instructions.

1. Identify change scope and the required claims. Select checks, build targets and environments.
2. Run deterministic policy checks, language lint and relevant builds/tests; verify actual exit statuses.
3. Exercise negative controls and boundaries when relevant; separate simulation from target evidence.
4. Record versions, revision, configuration, inputs and results. Flag missing tooling or hardware as blocked.
5. Do not claim correctness, WCET, safety or compliance beyond the evidence.
