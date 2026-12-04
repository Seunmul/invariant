# Invariant engineering instructions

- Before applying Invariant, identify the user-approved adoption decisions.
  If missing, ask how each standard, skill, profile and entry point applies;
  use `.invariant/templates/adoption.md` and INV-STD-007. Do not assume precedence.
- Apply only agreed rules and skills; the following guidance is conditional on
  that scope.
- Before editing, read the principles and architecture under `.invariant/standards/`;
  load other standards as relevant to the change.
- Use the matching skill for substantial design, implementation, documentation
  or review.
- Apply `recursive-why` throughout the work to resolve material decisions and
  challenge claims against evidence (INV-STD-007).
- Invoke `escape-deadlock` automatically after five recursive-why rounds or
  earlier on reasoning stagnation; follow the recursive-why counter protocol.
- Preserve user changes and local conventions; document exceptions.
- Keep names, directories, code, artifacts and design documentation aligned.
- Apply the hierarchy and completeness tests of INV-STD-001 to all outputs;
  follow INV-STD-001 and INV-STD-004 for concise, technical, reproducible outputs
  with a clear and accurate storyline.
- Regenerate and verify the document index after changing indexed metadata
  as defined in INV-STD-004.
- Run applicable language profiles and `python3 .invariant/check.py`.
- Report actual evidence and limitations; lint alone does not establish safety.
