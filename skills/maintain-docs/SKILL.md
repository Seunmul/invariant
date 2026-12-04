---
name: maintain-docs
description: Create, reorganize, revise, or audit engineering Markdown, architecture diagrams, document naming, and metadata.
---

# Maintain docs

Read INV-STD-001, INV-STD-004 and the contracts relevant to the document under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.
Use `recursive-why` for material decisions and unresolved claims.

1. Identify the source of truth, audience and affected references; establish the
   storyline from purpose and prerequisites to outcome.
2. Decompose the document scope into non-overlapping sections; structure rules as lists, mappings as tables and steps in reading order.
3. Remove filler and duplicate claims; retain identifiers, contracts, constraints, rationale and evidence.
   Define terms and abbreviations; check diagram titles, reading direction and graphical legends.
   Include exact commands, prerequisites and expected results for procedures.
4. Check claims against implementation; update links, diagram sources and rendered assets together.
5. Regenerate the document index and graph when front matter changes.
6. Run the policy checker, index check and Markdown lint; report unresolved mismatches.
