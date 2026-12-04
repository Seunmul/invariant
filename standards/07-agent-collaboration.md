---
id: INV-STD-007
title: Agent collaboration
status: active
revision: 2
scope: AI-assisted development
---

# 7. Agent collaboration

Read project instructions and inspect the existing structure before editing.
For nontrivial changes, identify scope, expected contracts, impact and verification.
Prefer the smallest coherent change. Never invent repository state, test results,
interfaces or compliance claims. Do not expose private data or secrets.

Where independent review is available and authorized, divide roles into design,
implementation and review. A top-down reviewer traces requirements and design to
code and tests; a bottom-up reviewer reconstructs behavior and dependencies from
code and compares the design. Keep implementation ownership disjoint. Do not
treat agent agreement as test evidence.

A completion report MUST state changed files or components, relevant quality
checks and outcomes, unresolved limitations, and any assumptions or exceptions.
For review-only tasks, report findings with severity, location, violated contract
and a proposed correction; do not silently change code.
