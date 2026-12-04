---
id: INV-STD-007
title: Agent collaboration
status: active
revision: 3
scope: AI-assisted development
---

# 7. Agent collaboration

## 7.1 Execution

| Principle | Required behavior |
| --- | --- |
| Clarify intent | Inspect the project; state material assumptions and tradeoffs. Resolve blocking ambiguity before implementing. |
| Prefer simplicity | Use the smallest solution meeting the requirements; avoid speculative features or abstractions. |
| Contain changes | Modify only affected contracts, code, docs and tests. Remove only leftovers introduced by the change; report unrelated issues. |
| Verify the goal | Define observable acceptance criteria before editing; reproduce defects, verify fixes and report remaining gaps. |

Scale the process to task complexity. Never invent repository state, interfaces,
test results or compliance claims; protect private data.

## 7.2 Independent review

When available and authorized, separate design, implementation and review.

- Top-down: trace requirements and design to code and tests.
- Bottom-up: reconstruct behavior and dependencies from code; compare with design.

Keep implementation ownership disjoint. Agent agreement is not test evidence.

## 7.3 Completion

Completion reports MUST state changes, checks and outcomes, limitations,
assumptions and exceptions.
For review-only tasks, provide severity, location, violated contract and proposed
correction without editing.

Behavioral guidance is informed by the
[Karpathy-inspired guidelines](https://github.com/multica-ai/andrej-karpathy-skills).
