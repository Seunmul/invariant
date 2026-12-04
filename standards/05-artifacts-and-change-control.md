---
id: INV-STD-005
title: Artifacts and change control
status: active
revision: 6
scope: generated outputs and version control
depends_on: ["INV-STD-001"]
---

# 5. Artifacts and change control

## 5.1 Artifacts

An artifact is an identifiable output of engineering work.

- Separate authored source, generated source, transient build outputs, test evidence
  and distributable releases.
- Define the output directory and naming schema for each artifact type.
- Apply INV-STD-001: assign each artifact one authoritative category and
  account for required outputs; reference cross-category relations.
- Use stable component/type identifiers (IDs) and versions or run IDs when outputs coexist.
- Use explicit units and machine-readable measurement schemas.
- Make the artifact's role in the storyline traceable: purpose, authoritative
  input, producer, output and downstream consumer or verification.
- Generate outputs from their authoritative inputs; keep manual extensions
  in the owning source or documented extension points.
- Do not manually edit generated output unless the generator contract allows it.
- Provide a reproduction command and a check for stale committed outputs.
- Keep secrets and internal data outside public artifacts.

Record applicable provenance: generator/tool version, source revision, input
configuration, target/environment, run ID and output checksum. Do not associate
an artifact with a build without evidence.

## 5.2 Change control

| Item | Convention |
| --- | --- |
| Branch | Short-lived; `type/short-description` |
| Commit | One coherent change; `type(scope): imperative summary` |
| Commit types | feat, fix, refactor, docs, test, build, ci, chore |
| Pull request | Intent, scope, risks, checks and limitations |
| Release | MUST identify source revision, build configuration, quality results and limitations |

- Preserve unrelated work; avoid unauthorized history rewrites.
- Follow local approval and release rules.
- Do not publish, merge, delete branches or change protection without authorization.
