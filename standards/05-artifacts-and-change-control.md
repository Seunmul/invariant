---
id: INV-STD-005
title: Artifacts and change control
status: active
revision: 2
scope: generated outputs and version control
---

# 5. Artifacts and change control

## 5.1 Artifacts

Separate authored source, generated source, transient build outputs, test
evidence and distributable releases. Define an output directory and naming
schema for each artifact type. Include stable component/type identifiers and
version or run identity when multiple runs must coexist. Use explicit units
and machine-readable schemas for measurements.

For reproducibility, record generator/tool version, source revision, input
configuration, relevant target/environment, run identity and output checksum
where appropriate. Never claim that an artifact belongs to a build without
evidence. Do not manually edit generated output unless the generator contract
explicitly authorizes it. Retain secrets and internal data outside public
artifacts.

## 5.2 Change control

Use short-lived branches named `type/short-description`. Commit one coherent
change per commit using `type(scope): imperative summary`; use types feat, fix,
refactor, docs, test, build, ci or chore. Preserve unrelated work and avoid
history rewrites without authorization. Keep PR descriptions explicit about
intent, scope, risks, checks and known limitations.

A release MUST identify its source revision, build configuration, applicable
quality results and known limitations. Follow local approval and release rules.
Do not publish, merge, delete branches or change protection without authorization.
