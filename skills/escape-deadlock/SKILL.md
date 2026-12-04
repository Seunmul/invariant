---
name: escape-deadlock
description: Challenge a recursive-why review from a different perspective to escape reasoning stagnation or a local optimum. Invoke automatically after five completed recursive-why question rounds or earlier on circular reasoning, repeated assumptions, or stalled progress.
---

# Escape deadlock

Read INV-STD-001, INV-STD-007 and applicable contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout).

A reasoning deadlock is a review that repeats premises without gaining evidence
or resolving decisions. A local optimum is a defensible choice that appears
best only within the alternatives or assumptions already considered.

## Trigger

Follow the round counter and early triggers in `recursive-why`.
Do not wait for user invocation.

## Change perspective

1. Identify the current decision, repeated premises, evidence and hard constraints.
2. Select a materially different lens from the current review (see table below).
3. Construct a plausible alternative or falsifiable counterexample.
   Preserve hard constraints and approved scope; do not invent evidence.
4. Compare the alternative and current decision against the same acceptance
   criteria. Identify the evidence needed to distinguish them.
5. Return one disposition: retain the decision with rationale, reopen affected
   premises for further review, or report a blocked decision requiring user input.
   Do not force a change merely to produce disagreement.

| Lens | Challenge |
| --- | --- |
| Requirement | Is the assumed problem the actual problem? |
| Architecture | Would a different boundary, allocation or simpler design satisfy the contract? |
| Implementation | Could removing, replacing or reversing an assumption expose a better solution? |
| Verification | What counterexample or negative control would invalidate the current claim? |
| Operation | How would a different stakeholder, target environment or failure condition change the decision? |

Return the disposition to `recursive-why`; do not invoke it recursively from
this skill. A divergent perspective is a challenge, not independent test evidence.
