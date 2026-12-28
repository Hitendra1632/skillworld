# Going back to the last good version
Host command: [to confirm] once a host is chosen. On this computer, "current" is a link to a version folder:
`ln -sfn v1 current`, then stop the app and start `python3 current/app.py`.
## Tested
Local rehearsal, host command not tested. Run it again with `bash rehearsal/run.sh`.

| Moment | /health |
|---|---|
| v1 running | 200 ok |
| v2 running, broken on purpose | 503 database problem |
| rolled back to v1 | 200 ok |

The appointment typed in under v1 was still on the list afterwards.
## What going back does not undo
Changes to the database: appointments added or removed by the newer version stay as they are.
