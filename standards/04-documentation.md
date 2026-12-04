---
id: INV-STD-004
title: Documentation conventions
status: active
revision: 3
scope: engineering documents
---

# 4. Documentation conventions

## 4.1 Organization

Keep developer-facing design and process documents in `docs/`. Use two-digit
ordered chapter directories and files (e.g. `docs/02-design/01-architecture.md`).
Keep each sibling's order unique; numbering denotes reading order, not identity.
Keep stable document IDs across moves. Invariant standards use
`INV-STD-NNN`; consuming projects define their own unique IDs. Create an index
when navigation is not obvious. Consolidate overlapping authoritative
descriptions; link rather than duplicate. Generated documentation, externally mandated paths and README files
are exempt from the numbering rule; record project exceptions. For the built-in
checker, use `.invariant/exceptions.json` with an array of records containing an exact
repository-relative file `path` and a nonempty `reason`. An exception excludes
that file from the project source-path and Markdown checks; review it explicitly.
Installed Invariant standards and agent consistency checks are not exempted.
Do not globally disable checks to accommodate a single file.

## 4.2 Metadata

Each numbered engineering Markdown document MUST have YAML front matter with
`id`, `title`, `status` (draft, active or deprecated), `revision` (positive
integer) and `scope`. Use a stable project-unique ID. Do not change revision
for formatting alone unless the project requires it. An approved design change
updates the affected content and revision.

## 4.3 Markdown style

Use one H1, sequential heading levels, sentence-case headings, descriptive link
text, fenced code with language tags, and Markdown tables for exact mappings.
Use relative links for repository files and UTF-8 with LF. Prefer concise prose
and meaningful diagrams with explicit legends, boundaries and dependency arrows.
Number top-level sections for engineering specs with stable reading order.
Keep editable diagram sources near their rendered assets, and update both together.
Avoid stale screenshots and duplicate architectural descriptions.

## 4.4 Content structure

Select the representation by the information's logical structure. Consistent
meaning MUST take precedence over visual uniformity.

| Information | Representation |
| --- | --- |
| Context, purpose, design rationale | Concise prose |
| Independent requirements, constraints, or rules | Unordered list |
| Ordered steps or verification procedure | Numbered list |
| Definitions, attributes, interfaces, or exact mappings | Table |
| Component hierarchy, dependency, control or data flow | Diagram with explanation |
| Directory and file organization | Tree and responsibility mapping |
| Commands, configuration, or source examples | Fenced code block |
| Acceptance criteria and verification results | Checklist or table |

Each substantive section SHOULD have a clear purpose and a descriptive
heading. Give every independently verifiable requirement its own list item or
table row. Keep the condition, required behavior, and exceptions together.
For traceable requirements, use stable identifiers when appropriate.

Use prose for context and reasoning; do not bury independent rules or mapping
relationships in long paragraphs. Do not force prose into an artificial
table, split one idea into redundant bullets, or repeat the same information
in several representations without a justified need.

## 4.5 Management

Design specs state contracts and rationale; developer guides state how to build,
extend, verify or contribute; user guides state how to operate the product.
Mark superseded docs deprecated or consolidate intentionally. Verify links and
design-to-code mappings after changes. The source of truth is decided by the
documented project contract, not by whichever artifact was edited last.
