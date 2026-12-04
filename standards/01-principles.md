---
id: INV-STD-001
title: Engineering principles
status: active
revision: 9
scope: all projects
depends_on: []
---

# 1. Engineering principles

## 1.1 Quality objectives

| Identifier (ID) | Objective | Requirement |
| --- | --- | --- |
| P-01 | Correctness | Meet explicit requirements under stated assumptions. |
| P-02 | Semantic clarity | Names express role, units, ownership or behavior. |
| P-03 | Structural predictability | Locate entry points, responsibilities and extension points. |
| P-04 | End-to-end consistency | Requirements, design, code, tests and artifacts agree. |
| P-05 | Engineering discipline | Follow agreed conventions; justify exceptions. |
| P-06 | Verifiability | Support claims with reproducible evidence. |
| P-07 | Sustainability | Preserve readability and integrity through change. |
| P-08 | Logical continuity | Every output has a clear, accurate storyline. |

## 1.2 Hierarchy and completeness

All outputs MUST have a clear hierarchy and satisfy MECE (Mutually Exclusive, Collectively Exhaustive)
within their scope.

| Test | Requirement |
| --- | --- |
| Scope | Define purpose, boundary and exclusions. |
| Hierarchy | Identify parent-child relationships; use one sibling decomposition criterion. |
| Mutually exclusive | Assign one authoritative owner per responsibility or claim; avoid sibling overlaps. |
| Collectively exhaustive | Cover scope, boundaries and failures; identify gaps. |
| Cross-references | Separate dependencies from containment; link shared concerns. |

Do not invent levels or claim completeness without evidence.

## 1.3 Human accountability

Artificial intelligence (AI) output is a proposal, not proof of correctness.

- Developers MUST understand responsibilities, execution paths, data ownership, dependencies, failure behavior and resource constraints.
- Avoid speculative abstractions, incidental complexity, duplication and unexplained constants.
- Scale documentation and verification to risk and change scope; preserve boundaries and correctness over symmetry.
- Record exceptions with scope, rationale and verification.

## 1.4 Technical communication

All outputs, including agent responses, MUST be concise, precise and reproducible.

- State purpose, scope and conclusion before details.
- Use canonical technical terms and direct sentences.
- Specify prerequisites, inputs, actions, expected outputs and acceptance criteria.
- Distinguish facts, assumptions, decisions and unresolved issues.

## 1.5 Engineering storyline

Every output MUST have a storyline connecting purpose, premises, reasoning or
operation, and outcome, appropriate to its audience.

- Order relevant elements by prerequisite, causality or execution.
- Make transitions explicit; exclude unsupported claims and logical jumps.
- Connect child outputs to parent purposes.
- Use structure, identifiers, interfaces and references for code and data, not filler prose.

## 1.6 Normative language

| Term | Meaning |
| --- | --- |
| MUST | Required |
| SHOULD | Default; document justified deviations |
| MAY | Optional |

Rules apply within user-approved scope; neither Invariant nor local conventions
automatically prevail. Resolve conflicts under INV-STD-007; preserve safety,
legal and authorization constraints.
