---
name: escape-deadlock
description: Challenge a recursive-why review from a different perspective to escape reasoning stagnation or a local optimum. Invoke automatically after five completed recursive-why question rounds or earlier on circular reasoning, repeated assumptions, or stalled progress.
---

# Escape deadlock

Read INV-STD-001, INV-STD-007 and applicable contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout).

A reasoning deadlock repeats premises without progress. A local optimum is best
only among the assumptions or alternatives already considered.

## Trigger

Automatically follow the triggers in `recursive-why`.

## Change perspective

1. Identify the decision, repeated premises, evidence and hard constraints.
2. Select a materially different lens.
3. Construct an alternative or falsifiable counterexample within hard constraints and approved scope.
4. Compare against the same criteria; identify distinguishing evidence.
5. Retain with rationale, reopen affected premises or report a user-blocked decision.
   Do not force disagreement or invent evidence.

| Lens | Challenge |
| --- | --- |
| Requirement | Is the assumed problem the actual problem? |
| Architecture | Would a different boundary, allocation or simpler design satisfy the contract? |
| Implementation | Could removing, replacing or reversing an assumption expose a better solution? |
| Verification | What counterexample or negative control would invalidate the current claim? |
| Operation | How would a different stakeholder, target environment or failure condition change the decision? |

Return the disposition to `recursive-why`; do not invoke it recursively from
this skill. A divergent perspective is a challenge, not independent test evidence.
