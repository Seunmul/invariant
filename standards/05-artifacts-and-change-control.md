---
id: INV-STD-005
title: Artifacts and change control
status: active
revision: 8
scope: generated outputs and version control
depends_on: ["INV-STD-001"]
---

# 5. Artifacts and change control

## 5.1 Artifacts

An artifact is an identifiable engineering output.

- Categorize authored source, generated source, build outputs, test evidence
  and releases under INV-STD-001; link cross-category relationships.
- Define output paths, names, stable identifiers (IDs), versions or run IDs.
- Specify units and machine-readable measurement schemas.
- Trace purpose, authoritative input, producer, output and consumer or verification.
- Generate from authoritative inputs; place manual extensions in owning sources
  or documented extension points. Edit generated output only if authorized by its contract.
- Supply reproduction commands and stale-output checks; exclude secrets and internal data from public artifacts.

Record applicable provenance: tool/generator version, source revision, input
configuration, target, environment, run ID and checksum. Require evidence
before associating an artifact with a build.

## 5.2 Change control

| Item | Convention |
| --- | --- |
| Branch | Short-lived; `type/short-description` |
| Commit | One coherent change; `type(scope): imperative summary` |
| Commit types | feat, fix, refactor, docs, test, build, ci, chore |
| Pull request | Intent, scope, risks, checks and limitations |
| Release | MUST identify source revision, configuration, quality results and limitations |

Preserve unrelated work; follow approval and release rules. Do not rewrite
history, publish, merge, delete branches or change protection without authorization.
