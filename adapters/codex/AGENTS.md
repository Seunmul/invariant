# Invariant engineering instructions

- Before applying Invariant, confirm user-approved adoption under INV-STD-007;
  if missing, ask per element using `.invariant/templates/adoption.md`.
  Apply only agreed rules and skills; assume no precedence.
- Before editing, read the applicable contracts in `.invariant/standards/`.
- Read the architecture before changing interfaces, ownership or dependencies.
- For a small, reversible change with clear intent, use the existing contract and a focused check.
  Report the evidence inline. Add a plan or review log only when scope or risk warrants it.
- Use the matching skill for substantial work; apply `recursive-why` throughout.
- Invoke `escape-deadlock` after every five completed question rounds or earlier on stagnation
  (INV-STD-007).
- Preserve user changes and agreed conventions; document exceptions and align names, paths, code,
  artifacts and design.
- Apply INV-STD-001 and INV-STD-004: Mutually Exclusive, Collectively Exhaustive (MECE) structure, storyline and concise,
  technical, reproducible outputs.
- Regenerate and check the document index after metadata changes.
- Run applicable profiles and `python3 .invariant/check.py`; report evidence and limitations.
  Lint alone does not establish safety.
