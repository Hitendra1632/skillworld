# Rollback

On Fly.io (from its rollback guide, docs.fly.io/blueprints/rollback-guide, read 2026-12-29):

```
fly releases --app <app> --image
fly deploy --app <app> --image registry.fly.io/<app>:<deployment to go back to>
```

**This does not undo** changes to data or settings, and the old image must still be in Fly's registry.

## Tested
Local rehearsal, host command not tested. Two copies of the app, `current` pointing at one of them; v2 was broken on purpose (a document renamed).

| Step | Command | Health answer |
|---|---|---|
| v1 running | `APP_VERSION=v1 python3 server.py` in `current` | `{"status": "ok", "version": "v1"}` 200 |
| v2 put in place | `ln -sfn v2 current`, restart | `{"status": "failing", "version": "v2"}` 503 |
| Rolled back | `ln -sfn v1 current`, restart | `{"status": "ok", "version": "v1"}` 200 |
