---
id: INV-STD-003
title: Naming and coding conventions
status: active
revision: 9
scope: source and configuration
depends_on: ["INV-STD-002"]
---

# 3. Naming and coding conventions

## 3.1 Semantic naming

- Apply agreed naming rules throughout the project; justify excluded paths.
- Use one term per concept; name by responsibility, not history (`poc`, `final2`).
- Distinguish alternatives by behavior, target or contract; qualify vague labels
  (`reference`, `standard`, `data`, `manager`, `handler`).
- Short mathematical indices are acceptable within obvious local context.

| Element | Baseline |
| --- | --- |
| Source directory/file | lower_snake_case |
| Python variable/function/module | lower_snake_case |
| Python class | PascalCase |
| C function/type/variable | lower_snake_case |
| C++ variable/function | lower_snake_case |
| C++ class/struct | PascalCase |
| Constants/macros | UPPER_SNAKE_CASE |
| Skill directory | lower-kebab-case (tool format) |
| Documentation path | NN-lower-kebab-case.md (INV-STD-004) |

| Intent | Example |
| --- | --- |
| Units | `timeout_ms`, `buffer_size_bytes` |
| Boolean predicate | `is_ready` |
| Specific action | `acquire_spinlock` rather than `process` |

Preserve external application programming interfaces (APIs), mandated filenames
and application binary interface (ABI) conventions. Avoid redundant type
information unless required.

## 3.2 Implementation

- Follow the agreed language profile and formatter; avoid unrelated cosmetic edits.
- Keep cohesive functions without arbitrary length limits.
- Expose entry, validation, processing, output and failure paths through names and control flow.
- Align module ownership; avoid competing implementations.
- Initialize state and handle errors explicitly.
- Declare public interfaces in their owning module; avoid duplicate declarations
  and undocumented cross-layer access.
- Comment preconditions, postconditions and non-obvious decisions, not restatements.
- Avoid magic constants, silent error suppression and unexplained casts.

## 3.3 Systems C/C++

- Document applicable ownership, lifetime, nullability, thread/interrupt service routine (ISR) safety and lock order.
- Review integer conversion, alignment, overflow and bounds.
- Review volatile/atomic semantics, memory ordering, interrupt context and failures.
- Preserve ABI and protocol compatibility unless authorized and migrated.

Build success does not establish hardware timing or safety.
