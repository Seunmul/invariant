---
name: maintain-docs
description: Create, reorganize, revise, or audit engineering Markdown, architecture diagrams, document naming, and metadata.
---

# Maintain docs

Read the relevant project standards under `.invariant/standards/`
(or `standards/` in the Invariant checkout). Follow repository-specific instructions.

1. Identify the authoritative document and audience; avoid duplication.
2. Apply INV-STD-004: choose the appropriate content structure and remove filler.
   Retain stable IDs, contracts, constraints, rationale and evidence.
3. Verify architecture and behavior against the implementation; do not invent design facts.
4. Update inbound links, diagram sources and rendered assets when moved or changed.
5. Run the repository checker and Markdown lint; report unresolved mismatches.
