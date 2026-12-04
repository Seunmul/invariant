---
name: audit-quality
description: Review code, directory organization, artifacts, architecture, documentation, and convention compliance; perform top-down and bottom-up audits.
---

# Audit quality

Read INV-STD-001, INV-STD-002, INV-STD-004, INV-STD-006 and relevant contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.
Use `recursive-why` for material decisions and unresolved claims.

1. Fix the baseline: revision, user-approved scope, assumptions and applicable standards.
   Inspect the review log for missed or premature perspective shifts where applicable.
2. Top-down: trace requirements and design to implementation and tests.
3. Bottom-up: reconstruct behavior, entry points, ownership and dependencies.
4. Check hierarchy, scope coverage, ownership overlaps and storyline; inspect names, paths, document identity,
   definitions, diagram titles, direction and graphical legends, artifact provenance and tool results.
   Trace each conclusion back to premises and evidence; flag unexplained jumps or irrelevant content.
5. Report severity, violated contract, exact evidence, impact and correction.
   Distinguish failures, unverified assumptions and skipped checks.
6. For review-only requests, do not edit. Otherwise correct authorized findings and repeat affected checks.
