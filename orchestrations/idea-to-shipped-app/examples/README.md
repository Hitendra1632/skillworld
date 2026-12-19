# pantry
Tiny CLI to track food expiry dates. Python 3.9, standard library only.
## Use
    python3 -m pantry.cli add milk 2027-01-03
    python3 -m pantry.cli list
    python3 -m pantry.cli expiring --days 7
Use `--file path.json` to pick the data file (default ./pantry.json).
## Test
    cd project && python3 -m unittest
## Design
See architecture.md and adr/0001-json-file-storage.md.
(doc-coauthoring is a 3-stage interactive workflow; here run in one pass from the files above, the questions answered from input.md.)
