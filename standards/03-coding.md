---
id: INV-STD-003
title: Naming and coding conventions
status: active
revision: 7
scope: source and configuration
depends_on: ["INV-STD-002"]
---

# 3. Naming and coding conventions

## 3.1 Semantic naming

- Apply the agreed naming conventions to source files throughout the project,
  not only predefined directories. Record excluded paths and rationale.
- Use one canonical term per concept.
- Name by responsibility, not temporary history (`poc`, `new`, `final2`).
- Distinguish alternatives by behavior, target or contract, not vague labels
  such as `reference` or `standard` without a defined distinction.
- Qualify generic terms (`data`, `manager`, `handler`) with their actual role.
- Allow short local mathematical indices where their meaning is obvious.

| Element | Baseline |
| --- | --- |
| Source directory/file | lower_snake_case |
| Python variable/function/module | lower_snake_case |
| Python class | PascalCase |
| C function/type/variable | lower_snake_case |
| C++ variable/function | lower_snake_case |
| C++ class/struct | PascalCase |
| Constants/macros | UPPER_SNAKE_CASE |
| Skill directory | lower-kebab-case (external format) |
| Documentation path | NN-lower-kebab-case.md (see chapter 4) |

| Intent | Example |
| --- | --- |
| Units | `timeout_ms`, `buffer_size_bytes` |
| Boolean predicate | `is_ready` |
| Specific action | `acquire_spinlock` rather than `process` |

Preserve external APIs, tool-mandated filenames and established application binary interface (ABI) conventions.
Avoid redundant type information in names unless required by the project.

## 3.2 Implementation

- Follow the local language profile and formatter; avoid unrelated cosmetic edits.
- Keep functions cohesive without arbitrary line-count limits.
- Make the execution storyline visible through entry points, validation,
  processing, outputs and failure paths; use names and control flow rather
  than redundant comments.
- Align modules and functions with architectural ownership; avoid competing
  implementations of the same responsibility.
- Initialize state explicitly and handle errors.
- Declare public interfaces in their owning module; avoid duplicate
  declarations and undocumented cross-layer access.
- Comment preconditions, postconditions and non-obvious decisions, not restatements.
- Avoid magic constants, silent error suppression and unexplained casts.

## 3.3 Systems C/C++

- Document ownership, lifetime, nullability, thread/interrupt service routine (ISR) safety and lock order
  where applicable.
- Review integer conversions, alignment, overflow and bounds.
- Review volatile versus atomic semantics, memory ordering, interrupt context
  and failure paths.
- Preserve ABI and protocol compatibility unless a change is authorized and migrated.

A successful build does not establish hardware timing or safety.
