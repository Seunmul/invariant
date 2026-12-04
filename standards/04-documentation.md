---
id: INV-STD-004
title: Documentation conventions
status: active
revision: 12
scope: engineering documents
depends_on: ["INV-STD-002"]
---

# 4. Documentation conventions

## 4.1 Organization

- Number sibling engineering documents and directories uniquely with two digits under `docs/`
  (e.g. `docs/02-design/01-architecture.md`).
- Preserve document identifiers (IDs) across moves; use project-unique IDs
  (Invariant: `INV-STD-NNN`).
- Link authoritative content and index unclear navigation.
- Exempt generated documentation, mandated paths and README files from numbering.

Record project exceptions in `.invariant/exceptions.json` as an array:

| Field | Requirement |
| --- | --- |
| `path` | Exact repository-relative file path |
| `reason` | Nonempty rationale |

Exceptions cover project source-path and Markdown checks, not installed standards
or agent consistency. Review exceptions; avoid global suppression.

## 4.2 Metadata

Numbered documents MUST have YAML (YAML Ain't Markup Language) front matter:

| Field | Requirement |
| --- | --- |
| `id` | Stable, project-unique identifier |
| `title` | Document title |
| `status` | draft, active or deprecated |
| `revision` | Positive integer; increment on approved content changes |
| `scope` | Applicable system or subject |
| `depends_on` | Optional JavaScript Object Notation (JSON) array of prerequisite IDs; default `[]` |

Formatting alone does not change the revision unless required.

## 4.3 Document relationships

- Reference prerequisites by ID; reject unknown, duplicate, self and cyclic dependencies.
- Index `docs/`, `standards/` and `.invariant/standards/`; exclude README files,
  templates and approved project exceptions.
- Share metadata validation with the checker; generate index and graph from front matter.
- Regenerate and check after metadata changes; never edit generated files.

Run `python3 .invariant/generate_document_index.py --render` (checkout:
`scripts/generate_document_index.py`). Add `--check` to verify.
Graphviz is required only for Portable Network Graphics (PNG) rendering or verification.

## 4.4 Markdown and figures

- Use one level-one heading (H1), sequential levels, sentence case and descriptive links.
- Number sections by hierarchy; match numbered paths where applicable.
- Use 8-bit Unicode Transformation Format (UTF-8), line feed (LF), relative
  links and language-tagged fences.
- Render precise titles at the top of figures; label boundaries and relationships.
- Read horizontally left-to-right, vertically top-to-bottom; default process flow is left-to-right.
  Declare other directions; distinguish reverse feedback arrows in the legend.
- Maintain editable sources and rendered assets; embed static images for unreliable source rendering.
- Remove stale screenshots and redundant architecture descriptions.

## 4.5 Terms and notation

- Define unfamiliar or context-specific terms before use; expand abbreviations at first use,
  in an introductory glossary or footnote; use canonical terms.
- Pair every visual encoding (shape, symbol, line, arrow, color) with a visual sample and
  meaning in a legend; identify decorative elements.
- Keep legends with or immediately below figures; state applicable units,
  directions and interpretations.

## 4.6 Content structure

Choose by meaning, not visual uniformity.

| Information | Representation |
| --- | --- |
| Context, purpose, rationale | Concise prose |
| Independent rules or constraints | Unordered list |
| Ordered procedure | Numbered list |
| Definitions, attributes, interfaces, mappings | Table |
| Hierarchy, dependencies, control/data flow | Diagram and explanation |
| File organization | Tree and responsibility mapping |
| Commands or source | Fenced code block |
| Criteria and results | Checklist or table |

- Apply INV-STD-001 hierarchy, MECE and storyline to sections and figures.
- Use descriptive headings and one verifiable rule per item; keep conditions,
  behavior and exceptions together with traceable IDs.
- Distinguish containment, dependency and process order in legends.
- Specify procedure prerequisites, commands, working directory, expected results
  and failure handling.
- Remove filler, not rationale, constraints or evidence; avoid arbitrary counts.

## 4.7 Management

| Document type | Purpose |
| --- | --- |
| Design specification | Contracts and rationale |
| Developer guide | Build, extend and verify |
| User guide | Operate the product |

Consolidate or deprecate superseded documents; verify links and design-to-code
mappings against authoritative project contracts.
