---
name: recursive-why
description: Recursively question engineering decisions, assumptions, and evidence across requirements, design, implementation, documentation, verification, and review. Use to resolve ambiguity, challenge rationale, and detect contradictions before or during changes.
---

# Recursive why

Read INV-STD-001, INV-STD-007 and applicable contracts under `.invariant/standards/`
(or `standards/` in the Invariant checkout).

Apply this skill across all stages, not as a separate engineering phase.

## Question the decision

| Dimension | Question |
| --- | --- |
| Intent | What requirement or problem justifies this decision? |
| Responsibility | Why does this element exist here, with this name and boundary? |
| Alternatives | What simpler option or counterexample changes the decision? |
| Consistency | Do the design, code, documents and artifacts agree? |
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
