---
name: recursive-why
description: Recursively question engineering decisions, assumptions, and evidence across requirements, design, implementation, documentation, verification, and review. Use to resolve ambiguity, challenge rationale, and detect contradictions before or during changes.
---

# Recursive why

Read INV-STD-001, INV-STD-007 and applicable contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout).

Apply this skill across all agreed stages, not as a separate engineering phase.
First resolve unapproved Invariant adoption decisions under INV-STD-007.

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

1. Identify a material decision or claim, its scope and acceptance criterion.
2. Inspect authoritative requirements, standards, code, tests and artifacts before asking.
3. Decompose unresolved premises into dependent questions; resolve prerequisites first.
4. Answer from evidence where possible. Ask the user only for undecidable intent,
   tradeoffs or authorization; present the question, impact and recommended answer.
5. Challenge each answer with a relevant alternative, boundary case or counterexample.
   Recursively investigate only new premises that could change the outcome.
6. Record confirmed decisions, rationale, evidence references and remaining gaps in
   the owning document or report. Update affected acceptance criteria and contracts
   within the authorized scope; respect review-only requests.

## Escape reasoning deadlock

A question round is one material question, its answer and evaluation of that
answer. Count completed rounds across the active review tree, including nested
branches, not user messages or tool calls.

- Start the counter at zero for a new review; preserve it across stages of
  the same review.
- After five completed rounds, immediately invoke `escape-deadlock` before
  the next round or closure.
- Invoke earlier if reasoning becomes circular, premises recur without new
  evidence, progress stalls, or a material alternative remains unexplored.
- Record the escape disposition and reset the counter after the escape returns.
  Escape analysis itself does not count as a question round.
- For substantial reviews, record rounds, evidence and shifts using
  `.invariant/templates/review_log.md` (checkout: `templates/review_log.md`).
  The log is evidence of reported activity, not proof of executed invocations.
- Resume only affected branches. Do not repeatedly escape without new evidence
  or changed premises; report a blocked decision instead.

Use the skill mechanism when available; otherwise read and execute the installed
`escape-deadlock/SKILL.md` instructions directly. This is an agent-managed
invocation protocol, not a runtime scheduler.

## Stop or reopen

- Close a question when its material premises are resolved and the decision has
  support appropriate to the stage. Record planned checks separately from actual evidence.
- Stop a branch at a documented constraint, explicit assumption or blocked decision.
  Mark its limitation; never treat an unresolved assumption as proof.
- Do not repeat settled questions without changed inputs, contradictions or new evidence.
  Avoid speculative branches and unnecessary user interruptions.
- Reopen affected decisions when their premises change; recheck dependent outputs.
- Before declaring completion, require actual evidence for applicable acceptance criteria
  or explicitly report unmet criteria and limitations.
