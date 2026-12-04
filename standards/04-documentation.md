---
id: INV-STD-004
title: Documentation conventions
status: active
revision: 4
scope: engineering documents
---

# 4. Documentation conventions

## 4.1 Organization

- Keep engineering documents in `docs/` with unique, two-digit sibling order
  (e.g. `docs/02-design/01-architecture.md`).
- Preserve document IDs across moves. Invariant uses `INV-STD-NNN`; projects
  define their own unique IDs.
- Index unclear navigation and link to authoritative content instead of
  duplicating it.
- Exempt generated documentation, externally mandated paths and README files
  from numbering. Record project exceptions.

The checker reads `.invariant/exceptions.json`: an array of records with an exact
repository-relative file `path` and a nonempty `reason`. Exceptions apply to
project source-path and Markdown checks, not installed standards or agent
consistency. Review exempt files; never disable checks globally for one file.

## 4.2 Metadata

Each numbered engineering document MUST have YAML front matter:

| Field | Requirement |
| --- | --- |
| `id` | Stable, project-unique identifier |
| `title` | Document title |
| `status` | draft, active or deprecated |
| `revision` | Positive integer; increment on approved content changes |
| `scope` | Applicable system or subject |

Formatting alone does not change the revision unless required by the project.

## 4.3 Markdown style

- Use one H1, sequential heading levels, sentence case and descriptive links.
- Number engineering specification sections in reading order.
- Use UTF-8, LF, relative repository links and language-tagged code fences.
- Label diagram boundaries, dependencies and legends; maintain editable sources
  with rendered assets.
- Remove stale screenshots and redundant architectural descriptions.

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

Use descriptive headings. Give each verifiable rule its own list item or row,
including conditions, behavior and exceptions. Use stable IDs when traceability
is needed.

Omit filler and repeated explanations. Retain rationale, constraints, exceptions
and evidence; avoid artificial formats or arbitrary word and section counts.

## 4.5 Management

| Document type | Purpose |
| --- | --- |
| Design specification | Contracts and rationale |
| Developer guide | Build, extend, verify and contribute |
| User guide | Operate the product |

Deprecate or consolidate superseded documents. Verify links and design-to-code
mappings after changes. The documented project contract defines the source of truth.
