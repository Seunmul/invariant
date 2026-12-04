# Invariant engineering instructions

- Before applying Invariant, confirm user-approved adoption under INV-STD-007;
  if missing, ask per element using `.invariant/templates/adoption.md`.
  Apply only agreed rules; assume no precedence.
- Read principles, architecture and applicable contracts in `.invariant/standards/`.
- Use the matching skill for substantial work; apply `recursive-why` throughout.
- Invoke `escape-deadlock` every five question rounds or earlier on stagnation
  (INV-STD-007).
- Preserve user changes; document exceptions and align names, paths, code,
  artifacts and design.
- Apply INV-STD-001 and INV-STD-004: Mutually Exclusive, Collectively Exhaustive (MECE) structure, storyline and concise,
  technical, reproducible outputs.
- Regenerate and check the document index after metadata changes.
- Run applicable profiles and `python3 .invariant/check.py`; report evidence and limitations.
  Lint alone does not establish safety.
