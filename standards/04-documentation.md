---
id: INV-STD-004
title: Documentation conventions
status: active
revision: 10
scope: engineering documents
depends_on: ["INV-STD-002"]
---

# 4. Documentation conventions

## 4.1 Organization

- Keep engineering documents in `docs/` with unique, two-digit sibling order
  (e.g. `docs/02-design/01-architecture.md`).
- Preserve document identifiers (IDs) across moves. Invariant uses `INV-STD-NNN`; projects
  define their own unique IDs.
- Index unclear navigation and link to authoritative content instead of
  duplicating it.
- Exempt generated documentation, externally mandated paths and README files
  from numbering. Record project exceptions.

The checker reads `.invariant/exceptions.json`: an array of records containing:

| Field | Requirement |
| --- | --- |
| `path` | Exact repository-relative file path |
| `reason` | Nonempty exception rationale |

- Exempt only project source-path and Markdown checks, not installed standards
  or agent consistency.
- Review exempt files; do not disable checks globally for one file.

## 4.2 Metadata

Each numbered engineering document MUST have YAML (YAML Ain't Markup Language)
front matter:

| Field | Requirement |
| --- | --- |
| `id` | Stable, project-unique identifier |
| `title` | Document title |
| `status` | draft, active or deprecated |
| `revision` | Positive integer; increment on approved content changes |
| `scope` | Applicable system or subject |
| `depends_on` | Optional JavaScript Object Notation (JSON) array of prerequisite document IDs; default `[]` |

Formatting alone does not change the revision unless required by the project.

## 4.3 Document relationships

- Reference prerequisite documents by stable ID, not path.
- Reject unknown IDs, duplicate references, self-dependencies and cycles.
- Generate the index and graph from front matter; never edit generated files.
- After relationship changes, regenerate the index and graph. Verify with
  the generator's `--check` option.
- Index front matter in `docs/`, `standards/` and installed
  `.invariant/standards/`; exclude README files, templates and approved project
  exceptions. Validate metadata against the same contract as the checker.
- Run `python3 .invariant/generate_document_index.py --render` from an installed
  project (use `scripts/generate_document_index.py` in this checkout).
  Graphviz is required only when rendering or verifying the Portable Network Graphics (PNG) image.

## 4.4 Markdown style

- Use one level-one heading (H1), sequential heading levels, sentence case and descriptive links.
- Number engineering specification sections by hierarchy and reading order;
  match chapter numbers to numbered document paths where applicable.
- Apply INV-STD-001: organize headings and diagram groups from parent scope
  to child detail; keep sibling sections mutually exclusive and collectively
  exhaustive for that scope.
- Use 8-bit Unicode Transformation Format (UTF-8), line feed (LF), relative
  repository links and language-tagged code fences.
- Render a precise, descriptive title at the top of every figure or diagram.
- Order figures and explanations left-to-right horizontally and top-to-bottom
  vertically. Default process flow is left-to-right; explicitly identify a
  vertical or other reading direction when used.
- Distinguish reverse arrows for feedback or other intentional relationships
  from the primary flow in the legend.
- Label diagram boundaries, dependencies and legends; maintain editable sources
  with rendered assets.
- Embed static rendered images when the target viewer cannot reliably render
  diagram source.
- Remove stale screenshots and redundant architectural descriptions.

## 4.5 Terms and notation

- Define unfamiliar or context-specific terms before relying on them.
- Expand abbreviations at first use or in an explicit introductory glossary or
  footnote. Preserve the canonical term throughout the document.
- A reader MUST be able to identify the meaning of every diagram shape, symbol,
  line, arrow, color or other visual encoding from its legend.
- Pair each visual encoding with a rendered sample and its meaning in the
  legend. A prose-only legend is insufficient.
- Explicitly identify decorative elements that carry no semantic distinction.
  Keep the legend with the figure or immediately below it.
- Add a unit, direction and interpretation wherever a visual measurement
  or relationship requires one.

## 4.6 Content structure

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

- Establish the storyline before writing: purpose, prerequisites, logical
  progression and outcome. Apply INV-STD-001 to each section and figure.
- Use descriptive headings and one item or row per verifiable rule.
- Distinguish decomposition from dependencies and process order; identify
  each relationship in the diagram legend.
- Keep conditions, behavior and exceptions together; use stable IDs for traceability.
- Apply the technical communication rules of INV-STD-001.
- Write procedures in execution order with prerequisites, exact commands,
  working directory, expected results and failure handling.
- Omit filler and repetition without losing rationale, constraints or evidence.
- Avoid artificial formats and arbitrary word or section counts.

## 4.7 Management

| Document type | Purpose |
| --- | --- |
| Design specification | Contracts and rationale |
| Developer guide | Build, extend, verify and contribute |
| User guide | Operate the product |

- Deprecate or consolidate superseded documents.
- Verify links and design-to-code mappings after changes.
- Use the documented project contract as the source of truth.
