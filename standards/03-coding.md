---
id: INV-STD-003
title: Naming and coding conventions
status: active
revision: 2
scope: source and configuration
---

# 3. Naming and coding conventions

## 3.1 Semantic naming

Use one concept and one canonical term throughout the system. Name by
responsibility, not temporary history (`poc`, `new`, `final2`) or vague
implementation label (`data`, `manager`, `handler`) without qualifying context.
Short local mathematical indices are acceptable where meaning is obvious.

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

External APIs, tool-mandated filenames and established ABI conventions are
exceptions; do not rename blindly. Prefer names that indicate units
(`timeout_ms`, `buffer_size_bytes`), boolean predicates (`is_ready`), and
specific actions (`acquire_spinlock`, not `process`). Avoid encoding redundant
types into names unless an established project convention requires it.

## 3.2 Implementation

Use the local language profile and formatter; avoid cosmetic churn unrelated
to the task. Keep functions cohesive; avoid arbitrary line-count limits.
Explicitly initialize state and handle errors. Describe preconditions,
postconditions and non-obvious decisions in comments; do not restate code.
Avoid magic constants, silent error suppression and unexplained type casts.

For C/C++ system code, document resource ownership and lifetime, nullability,
thread/ISR safety and lock order where applicable. Review integer conversions,
alignment, overflow, bounds, volatile vs atomic semantics, memory ordering,
interrupt context and failure paths. Do not infer hardware timing or safety
properties from a successful build. Preserve ABI and protocol compatibility
unless change is authorized and migrated.
