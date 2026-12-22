# RUN-NOTES: literature-review

A made-up example run. The outputs were written by hand following each step's `how`; the skills were not run as a live autopilot and the judge skill was not run. Checks below were run with a Python standard library script on these files (2026-12-22).

## Checks run
- enough-papers: pass (17 different DOIs).
- links-resolve: pass (doi.org returned 302 for all 17; the publisher pages behind the redirect were not opened).
- metadata-matches: pass (titles match Crossref).
- table-complete: pass (17 rows).
- claims-cited: pass for the four theme sections; the two uncited sentences are in "Limits and gaps".
- bibtex-parses: pass (brace balance, unique keys, author, title, year).
- search-recorded: pass.

## Limits of this example
- No keyword search was run; candidate DOIs came from the assistant's knowledge and were then checked. A real run records its queries.
- Findings come from OpenAlex abstracts only; no full text was read.

## Not tested
- Zotero, Scholar alerts and PDF folder connections.
