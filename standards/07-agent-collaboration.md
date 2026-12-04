---
id: INV-STD-007
title: Agent collaboration
status: active
revision: 12
scope: AI-assisted development
depends_on: ["INV-STD-006"]
---

# 7. Agent collaboration

An agent is an artificial intelligence (AI) coding assistant acting on project instructions.

## 7.1 Project adoption

Before application, inspect project conventions and ask the user how each
Invariant standard, skill, profile and entry point applies.

| Disposition | Meaning |
| --- | --- |
| Adopt | Apply within agreed scope. |
| Adapt | Use the agreed project-specific rule. |
| Omit | Do not apply within agreed scope. |

- Use the adoption template; group only identical decisions and scopes.
- Explain conflicts, alternatives, consequences and a recommendation.
- Record approval, scope, rationale and verification; installation is not consent.
- Preserve the project while material decisions are unresolved; reconfirm only changed or conflicting decisions.

## 7.2 Execution

| Principle | Behavior |
| --- | --- |
| Clarify intent | Inspect context; state material assumptions and tradeoffs; resolve blocking ambiguity before implementation. |
| Prefer simplicity | Use the smallest sufficient solution. |
| Contain changes | Modify only affected contracts, code, docs and tests; remove only introduced leftovers; report unrelated issues. |
| Verify the goal | Define observable acceptance criteria before editing; reproduce defects, verify fixes, report gaps. |

Scale effort to complexity; protect private data and never invent state or evidence.

## 7.3 Recursive questioning

Use `recursive-why` across all agreed stages to resolve material decisions and
claims. Follow its question, counter, stopping and reopening protocol.
Invoke `escape-deadlock` after five completed rounds or earlier on stagnation;
evaluate a different perspective against the same criteria.

For substantial reviews, log rounds, evidence, invocation counts, early shifts, dispositions and unresolved branches.
Questioning supplements implementation, tests and independent review.

## 7.4 Independent review

When available and authorized, separate design, implementation and review;
keep implementation ownership disjoint.

- Top-down: trace requirements and design to code and tests.
- Bottom-up: reconstruct behavior and dependencies from code; compare with design.

After remediation, repeat affected gates and both review directions until
criteria pass or gaps are reported.
Agent agreement is not test evidence.

## 7.5 Completion

Follow INV-STD-001 and INV-STD-004. Connect findings to evidence, impact and decisions.

| Report | Required content |
| --- | --- |
| Completion | Changes, checks, outcomes, assumptions, limitations, exceptions |
| Review only | Severity, location, violated contract, evidence, proposed correction; no edits |

Influences: [Karpathy-inspired guidelines](https://github.com/multica-ai/andrej-karpathy-skills),
[Matt Pocock's grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md).
