---
id: INV-STD-007
title: Agent collaboration
status: active
revision: 10
scope: AI-assisted development
depends_on: ["INV-STD-006"]
---

# 7. Agent collaboration

An agent is an artificial intelligence (AI) coding assistant acting on project instructions.

## 7.1 Execution

| Principle | Required behavior |
| --- | --- |
| Clarify intent | Inspect the project; state material assumptions and tradeoffs. Resolve blocking ambiguity before implementing. |
| Prefer simplicity | Use the smallest solution meeting the requirements; avoid speculative features or abstractions. |
| Contain changes | Modify only affected contracts, code, docs and tests. Remove only leftovers introduced by the change; report unrelated issues. |
| Verify the goal | Define observable acceptance criteria before editing; reproduce defects, verify fixes and report remaining gaps. |

- Scale the process to task complexity.
- Never invent repository state, interfaces, test results or compliance claims.
- Protect private data.

## 7.2 Project adoption

Before first application, inspect the project and ask the user how to apply
each Invariant element. Propose a concise decision table using the adoption template.

| Disposition | Meaning |
| --- | --- |
| Adopt | Use the proposed Invariant rule within the agreed scope. |
| Adapt | Use an explicitly agreed project-specific rule or configuration. |
| Omit | Do not apply the element within the agreed scope. |

- Cover standards, skills, tool profiles and agent entry points; group decisions
  only when their disposition and scope are identical.
- Explain conflicts, alternatives, consequences and a recommended choice.
- Record approved decisions, scope, rationale and verification. Do not assume
  precedence or consent from installation alone.
- Keep the existing project unchanged while a material decision is unresolved.
  Reconfirm only changed or conflicting decisions, not settled choices.

## 7.3 Recursive questioning

Apply `recursive-why` across requirements, design, implementation,
documentation, verification and review.

- Question material decisions, assumptions and claims; trace dependent premises
  to authoritative sources.
- Resolve evidence-based questions independently; ask users only for material
  unresolved intent, tradeoffs or authorization.
- Record the decision, rationale, evidence or planned checks, and unresolved gaps.
- Close resolved branches; reopen only when inputs, assumptions or evidence change.
- Stop when further questions cannot materially affect the outcome.
  Report blocked or unresolved criteria; never convert planned checks into evidence.

- Invoke `escape-deadlock` after every five completed question rounds or earlier
  on stagnation; evaluate a materially different perspective against the same
  criteria. Capture the disposition and reset the counter.
- For substantial reviews, keep a round and perspective-shift log with evidence.
  Record the actual invocation count, early triggers and unresolved branches.

Scale depth to risk. Use the stage-specific skill to execute work; questioning
does not replace implementation, tests or independent review.

## 7.4 Independent review

When available and authorized, separate design, implementation and review.

- Top-down: trace requirements and design to code and tests.
- Bottom-up: reconstruct behavior and dependencies from code; compare with design.

Keep implementation ownership disjoint. Agent agreement is not test evidence.
After remediation, repeat affected gates and both review directions until
criteria pass or remaining gaps are explicitly reported.

## 7.5 Completion

Reports MUST follow the hierarchy and completeness tests of INV-STD-001
and the technical communication, storyline and reading-order rules of
INV-STD-001 and INV-STD-004. Connect each finding to its evidence, impact
and resulting decision.

Reports MUST include the following applicable information:

| Report type | Required content |
| --- | --- |
| Completion | Changes, checks and outcomes, limitations, assumptions and exceptions |
| Review only | Severity, location, violated contract and proposed correction; no edits |

Behavioral guidance is informed by the
[Karpathy-inspired guidelines](https://github.com/multica-ai/andrej-karpathy-skills)
and [Matt Pocock's grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md).
