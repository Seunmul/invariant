---
id: INV-STD-007
title: Agent collaboration
status: active
revision: 6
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

## 7.2 Independent review

When available and authorized, separate design, implementation and review.

- Top-down: trace requirements and design to code and tests.
- Bottom-up: reconstruct behavior and dependencies from code; compare with design.

Keep implementation ownership disjoint. Agent agreement is not test evidence.
After remediation, repeat affected gates and both review directions until
criteria pass or remaining gaps are explicitly reported.

## 7.3 Completion

Reports MUST follow the hierarchy and completeness tests of INV-STD-001
and the technical communication and reading-order rules of INV-STD-001 and INV-STD-004.

Reports MUST include the following applicable information:

| Report type | Required content |
| --- | --- |
| Completion | Changes, checks and outcomes, limitations, assumptions and exceptions |
| Review only | Severity, location, violated contract and proposed correction; no edits |

Behavioral guidance is informed by the
[Karpathy-inspired guidelines](https://github.com/multica-ai/andrej-karpathy-skills).
