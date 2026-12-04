---
name: audit-quality
description: Review code, directory organization, artifacts, architecture, documentation, and convention compliance; perform top-down and bottom-up audits.
---

# Audit quality

Read the relevant project standards under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow repository-specific instructions.

1. Fix the review baseline (revision, scope, assumptions) and inspect the applicable standards.
2. Top-down: trace requirements and contracts into implementation and verification.
3. Bottom-up: infer actual behavior, entry points, ownership and dependencies; compare with design.
4. Inspect names, paths, document identity, generated provenance and applicable tool results.
5. Report findings with severity, rule/contract, exact evidence, impact and corrective recommendation.
6. Distinguish observed failures, unverified assumptions and skipped checks. Do not edit in review-only work.
