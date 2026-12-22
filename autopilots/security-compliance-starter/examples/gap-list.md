# Gap list: ISO/IEC 27001:2022 and SOC 2

Not legal advice. Not an audit opinion or a certification. Checked: the files in sample-project only. Not checked: hosting, GitHub settings, people and office controls.

Control ids are written from memory where marked [to confirm]; check them against your copy of the standard.

| Gap id | Control | Finding | Evidence | Status | Priority |
|---|---|---|---|---|---|
| G-1 | A.5.15, CC6.1 [to confirm] | F-1 | server.js:13 | gap | 1 |
| G-2 | A.8.5, A.8.24, CC6.1 [to confirm] | F-2 | server.js:8 | gap | 2 |
| G-3 | A.8.24, CC6.1 [to confirm] | F-3 | server.js:4 | gap | 3 |
| G-4 | A.8.15, CC7.2 [to confirm] | F-4 | server.js:12 | partly | 4 |
| G-5 | A.8.8, CC7.1 [to confirm] | F-5 | .github/workflows/ci.yml:8 | gap | 5 |
| G-6 | A.5.1, CC5.3 [to confirm] | No written security policy | not found: searched SECURITY.md, docs/, POLICY* | gap | 6 |
| G-7 | A.8.13, A1.2 [to confirm] | Backups | not found: searched for backup settings in the project | cannot tell from the code | 7 |
