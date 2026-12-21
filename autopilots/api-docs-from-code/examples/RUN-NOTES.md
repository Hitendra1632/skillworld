# RUN-NOTES: api-docs-from-code

Ran all 3 steps on an invented 4-function Python library. All documented examples were checked by running check_examples.py (prints "all documented examples behave as written").

## Issues
- api-and-interface-design is about designing APIs, not documenting them. Used in "inventory and inconsistencies" mode via `how`; told not to redesign or edit code.
- documentation-and-adrs covers inline comments, OpenAPI, READMEs and ADRs. The `how` limits it to writing one api-reference.md and not writing ADRs or editing source comments.
- hads is a niche format (SPEC/NOTE/BUG blocks). The last step is optional-feeling; it is useful for teams that feed docs to AI tools. Kept as a final step, with doc-style input to skip it if not wanted (conductor may skip when the person says no).
- Missing-slug behaviour differs across functions; this showed up in the notes and became "Known quirks".
- Engineer-level skills: audience developer only.

## Simulated
Nothing. Library and examples are invented.

## Autopilot changes made
- Checkpoint on api-notes.md (person confirms quirks before documenting).
- `how` added to every step; examples must be run, not guessed.
