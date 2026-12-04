---
name: maintain-docs
description: Create, reorganize, revise, or audit engineering Markdown, architecture diagrams, document naming, and metadata.
---

# Maintain docs

Read INV-STD-004 and the contracts relevant to the document under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow project instructions.

1. Identify the source of truth, audience and affected references.
2. Structure independent rules as lists, mappings as tables and ordered steps as numbered lists.
3. Remove filler and duplicate claims; retain identifiers, contracts, constraints, rationale and evidence.
   Define ambiguous terms and abbreviations; check diagram legends, including colors and symbols.
4. Check claims against implementation; update links, diagram sources and rendered assets together.
5. Regenerate the document index and graph when front matter changes.
6. Run the policy checker, index check and Markdown lint; report unresolved mismatches.
