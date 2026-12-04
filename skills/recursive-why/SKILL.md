---
name: recursive-why
description: Recursively question engineering decisions, assumptions, and evidence across requirements, design, implementation, documentation, verification, and review. Use to resolve ambiguity, challenge rationale, and detect contradictions before or during changes.
---

# Recursive why

Read INV-STD-001, INV-STD-007 and applicable contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout).

Apply across agreed stages; resolve adoption under INV-STD-007 first.

## Question the decision

| Dimension | Question |
| --- | --- |
| Intent | What requirement or problem justifies this decision? |
| Responsibility | Why does this element exist here, with this name and boundary? |
| Alternatives | What simpler option or counterexample changes the decision? |
| Consistency | Do the design, code, documents and artifacts agree? |
| Storyline | Does each step or claim follow from its prerequisites and support the intended outcome? |
| Evidence | What observation would prove or disprove the claim? |

## Resolve recursively

1. Identify a material decision or claim, scope and acceptance criterion.
2. Inspect authoritative requirements, contracts, code, tests and artifacts before asking.
3. Decompose unresolved premises; resolve prerequisites first.
4. Answer from evidence; ask users only for unresolved intent, tradeoffs or
   authorization. State impact and a recommendation.
5. Challenge answers with alternatives, boundaries or counterexamples; recurse
   only into material new premises.
6. Record decisions, rationale, evidence, planned checks and gaps in the owning
   document or report. Update authorized contracts and criteria; respect review-only scope.

## Escape reasoning deadlock

A round is a material question, answer and evaluation. Count rounds across the
active review tree, not messages or tool calls.

- Start at zero; preserve the counter across stages.
- After five completed rounds, immediately invoke `escape-deadlock` before
  the next round or closure.
- Invoke earlier if reasoning becomes circular, premises recur without new
  evidence, progress stalls, or a material alternative remains unexplored.
- Record the escape disposition and reset the counter on return; do not count escape analysis.
- Log substantial reviews using `.invariant/templates/review_log.md`
  (checkout: `templates/review_log.md`); logs do not prove invocation.
- Resume only affected branches. Do not repeatedly escape without new evidence
  or changed premises; report a blocked decision instead.

Invoke `escape-deadlock`, or read and execute `escape-deadlock/SKILL.md` directly. The agent manages
the counter; no runtime scheduler is provided.

## Stop or reopen

- Close supported decisions; distinguish planned checks from actual evidence.
- Stop at documented constraints, assumptions or blockers; record limitations.
  Never treat assumptions as proof.
- Reopen only on changed premises or material new evidence; recheck dependencies.
- Complete only with actual acceptance evidence or explicitly reported gaps.
