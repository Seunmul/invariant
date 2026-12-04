---
id: EH-STD-001
title: Engineering principles
status: active
revision: 1
scope: all projects
---

# 1. Engineering principles

## 1.1 Quality objectives

| ID | Objective | Requirement |
| --- | --- | --- |
| P-01 | Correctness | Satisfy explicit requirements under stated assumptions. |
| P-02 | Semantic clarity | Names express actual role, units, ownership or behavior. |
| P-03 | Structural predictability | A reader can locate entry points, responsibilities and extension points. |
| P-04 | End-to-end consistency | Requirements, design, code, tests and artifacts describe the same system. |
| P-05 | Engineering discipline | Apply explicit conventions without arbitrary exceptions. |
| P-06 | Verifiability | Back claims with reproducible tests, checks or review evidence. |
| P-07 | Sustainability | Preserve readability and integrity as people, agents and requirements change. |

## 1.2 Human accountability

A developer must be able to explain the code's responsibilities, execution paths,
data ownership, dependencies, failure behavior and relevant resource constraints.
AI output is a proposed engineering change, not evidence of correctness.

Avoid speculative abstractions, duplicate truths, unexplained constants and
incidental complexity. Scale documentation and verification to risk and change
scope. Do not sacrifice a clear boundary or correctness for stylistic symmetry.
Record justified exceptions with scope, rationale and verification.

For normative statements, MUST is required, SHOULD is a default with a documented
reason for deviation, and MAY is optional. Local project constraints take priority
when explicitly documented; safety requirements and user authorization are not
overridden by this harness.
