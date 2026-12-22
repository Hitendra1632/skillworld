# Rollback

This is a local rehearsal; the host command is not tested.
Local command: `ln -sfn releases/<previous> current` and restart the server.
Host command: [to confirm] once a host is chosen.

Rolling back does not undo database changes or emails already sent.

## Tested
Script run in a throwaway folder holding `releases/v1` and `releases/v2`:

```
set -e
run() { ln -sfn "releases/$1" current; APP_VERSION=$1 PORT=8799 node current/server.js > server-$1.log & PID=$!; sleep 1; echo "$1: $(curl -s -i http://127.0.0.1:8799/health | grep -E 'HTTP|ok' | tr -d '\r' | tr '\n' ' ')"; kill $PID; wait $PID 2>/dev/null || true; }
run v1
run v2
run v1
echo "current -> $(readlink current)"
```

Result:

```
v1: HTTP/1.1 200 OK {"ok":true,"version":"v1"} 
v2: HTTP/1.1 200 OK {"ok":true,"version":"v2"} 
v1: HTTP/1.1 200 OK {"ok":true,"version":"v1"} 
current -> releases/v1
```
