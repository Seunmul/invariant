---
name: audit-quality
description: Review code, directory organization, artifacts, architecture, documentation, and convention compliance; perform top-down and bottom-up audits.
---

# Audit quality

Read INV-STD-002, INV-STD-004, INV-STD-006 and relevant contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.

1. Fix the baseline: revision, scope, assumptions and applicable standards.
2. Top-down: trace requirements and design to implementation and tests.
3. Bottom-up: reconstruct behavior, entry points, ownership and dependencies.
4. Check names, paths, document structure and identity, term definitions, diagram legends, artifact provenance and tool results.
5. Report severity, violated contract, exact evidence, impact and correction.
   Distinguish failures, unverified assumptions and skipped checks.
6. For review-only requests, do not edit.
