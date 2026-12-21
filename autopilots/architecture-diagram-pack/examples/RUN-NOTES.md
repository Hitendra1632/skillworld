# RUN-NOTES: architecture-diagram-pack

Result: NOT run end to end. This example holds only what was actually done and checked.

## Done and checked

- autopilot.json passes the repo validator (schema, handoffs between steps, done_when rules); every skill named is a current final-set winner: codebase-design, diagram-design, and documentation-and-adrs as the fallback.
- components.md is a real result of step 1 on the scripts folder: names and the file:line values come from grep over scripts/ (the lines were looked up, not guessed). It is a partial map (7 of 15 scripts; the others are tests, issue and health helpers).

## Not done

- No diagram was drawn: steps 2 to 6 (system, sequence, data flow, name check, export) were not run, so there are no HTML or PNG examples here. Nothing in this folder pretends otherwise.
- The PNG export needs Python Playwright with a browser. It was not installed in the Python used for this build, and the diagram skill never installs it, so the PNG check could not be tried.
- The diagram skill's self_check.py and verify_geometry.py were not run.

## Known weak spots to watch on a first real run

- codebase-design is about module boundaries; here it is used to list components. It fits loosely. documentation-and-adrs is the fallback and fits no better.
- The Data flow type is built around role lanes. The autopilot tells the worker to use layers (inputs, code, stored data, outputs) instead; check that the result reads sensibly.
- There is no fallback for the three drawing steps: if diagram-design leaves the final set, this autopilot is dropped with a review entry rather than swapped.
