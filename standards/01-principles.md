---
id: INV-STD-001
title: Engineering principles
status: active
revision: 7
scope: all projects
depends_on: []
---

# 1. Engineering principles

## 1.1 Quality objectives

| Identifier (ID) | Objective | Requirement |
| --- | --- | --- |
| P-01 | Correctness | Satisfy explicit requirements under stated assumptions. |
| P-02 | Semantic clarity | Names express actual role, units, ownership or behavior. |
| P-03 | Structural predictability | A reader can locate entry points, responsibilities and extension points. |
| P-04 | End-to-end consistency | Requirements, design, code, tests and artifacts describe the same system. |
| P-05 | Engineering discipline | Apply explicit conventions without arbitrary exceptions. |
| P-06 | Verifiability | Back claims with reproducible tests, checks or review evidence. |
| P-07 | Sustainability | Preserve readability and integrity as people, agents and requirements change. |
| P-08 | Logical continuity | Every output has a clear, accurate storyline from purpose to outcome. |

## 1.2 Hierarchy and completeness

All engineering outputs MUST have a clear structure and satisfy MECE
(Mutually Exclusive, Collectively Exhaustive) within their declared scope.

| Test | Requirement |
| --- | --- |
| Scope | Define the parent purpose, boundary and exclusions. |
| Hierarchy | Make parent-child relationships explicit; use a consistent decomposition criterion among siblings. |
| Mutually exclusive | Assign each responsibility or claim to one authoritative owner; avoid overlapping sibling categories. |
| Collectively exhaustive | Cover the parent scope, including applicable boundary cases and failures; identify unresolved gaps. |
| Cross-references | Represent dependencies and shared concerns separately from containment; link rather than duplicate authority. |

Apply these tests to requirements, architecture, code organization, documents,
diagrams, artifacts and verification results. Do not invent unnecessary levels
or claim completeness without evidence.

## 1.3 Human accountability

Artificial intelligence (AI) output is a proposed engineering change, not evidence of correctness.

- Developers MUST understand responsibilities, execution paths, data ownership, dependencies,
  failure behavior and relevant resource constraints.
- Avoid speculative abstractions, incidental complexity, duplicated truths and unexplained constants.
- Scale documentation and verification to risk and change scope.
- Preserve boundaries and correctness over stylistic symmetry.
- Record exceptions with scope, rationale and verification.

## 1.4 Technical communication

All outputs, including agent responses, MUST be concise, precise and reproducible.

- State the purpose, scope and conclusion before technical detail.
- Use canonical technical terms and active, direct sentences; omit filler.
- Present prerequisites before dependent steps; state inputs, actions,
  expected outputs and acceptance criteria for executable procedures.
- Separate facts, assumptions, decisions and unresolved issues.

## 1.5 Engineering storyline

A storyline is the logical progression that connects an output's purpose,
premises, reasoning or operation, and result. Every engineering output MUST
have a storyline appropriate to its role and audience.

- State the central purpose or question; keep each element relevant to it.
- Order concepts by prerequisite, causal dependency or execution sequence.
- Make transitions explicit; do not introduce unsupported claims, unexplained
  jumps, or conclusions that do not follow from the evidence.
- Preserve the storyline at each level of decomposition; a child output
  contributes to the purpose of its parent.
- Use structure, identifiers, interfaces and references for code and
  machine-readable outputs; do not add narrative prose merely to satisfy this rule.

## 1.6 Normative language

| Term | Meaning |
| --- | --- |
| MUST | Required |
| SHOULD | Default; document the reason for any deviation |
| MAY | Optional |

Normative terms apply within the user-approved project scope. Invariant has no
unconditional precedence over project conventions, and project conventions do
not silently supersede Invariant. Resolve conflicts with the user as defined
in INV-STD-007. Preserve applicable safety, legal and authorization constraints.
