# Health check and logs

Address: `http://127.0.0.1:8787/health` when run locally with `npm start`.
Answer: HTTP 200, `{"ok":true,"version":"dev"}`.

Each request writes one JSON line with time, path (no query string), status and version. Example from the rehearsal:

```
{"time":"2026-12-22T06:29:52.584Z","path":"/health","status":200,"version":"v1"}
```

Alert to set up yourself once hosted: the health address fails twice in a row. Nothing was created in any tool.
