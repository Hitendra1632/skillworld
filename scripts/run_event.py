#!/usr/bin/env python3
"""Add one line to events.jsonl in an autopilot's output folder, so the viewer can show the work.

  python3 run_event.py OUTDIR TYPE [field=value ...]
  python3 run_event.py out run.start
  python3 run_event.py out step.start step=gather
  python3 run_event.py out judge verdict=partly missing="No attendee names"

Only listed fields are kept, secrets and personal details are hidden, and answers are never stored. It never fails a run: any problem
prints a short note and exits 0. plan.json beside this file (the autopilot's steps) fills in step titles.
"""
import datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "..", "native")):
    if os.path.exists(os.path.join(p, "redact.py")): sys.path.insert(0, p); break
MAX = 160
TYPES = {"run.start", "step.start", "step.progress", "step.end", "agent.spawn", "tool.request", "tool.connected", "ask", "answer", "artifact", "judge", "run.end", "error"}
FIELDS = {"step", "agent", "skill", "plain", "tool", "state", "saves", "question", "name", "status", "verdict", "missing", "message"}
ENUMS = {"state": {"connected", "not-connected", "skipped"}, "status": {"done", "failed", "skipped"}, "verdict": {"done", "partly", "not-done"}}


def clean(value):
    value = " ".join(str(value).split())[:MAX]
    try:
        import redact
        return redact.redact(value)
    except Exception:
        return ""   # without the secret remover, free text is dropped rather than stored as it is


def load_plan(path=None):
    try:
        with open(path or os.path.join(HERE, "plan.json"), encoding="utf-8") as f: return json.load(f)
    except (OSError, ValueError):
        return {}


def build(kind, pairs, plan, now=None):
    """The event dictionary, or None if the type is unknown."""
    if kind not in TYPES: return None
    ev = {"t": (now or dt.datetime.now().astimezone()).isoformat(timespec="seconds"), "type": kind}
    steps = plan.get("steps") or []
    if kind == "run.start":
        ev.update(autopilot=plan.get("autopilot", ""), steps=len(steps), plan=steps)
    for pair in pairs:
        key, sep, value = pair.partition("=")
        if not sep or key not in FIELDS: continue      # anything else, including answer text, is left out
        if key in ENUMS and value not in ENUMS[key]: continue
        if key == "name": value = os.path.basename(value)
        ev[key] = [clean(v) for v in value.split("|")][:8] if key == "missing" else (value if key in ENUMS else clean(value))
    if kind == "answer":
        ev = {k: v for k, v in ev.items() if k in ("t", "type", "step")}
    if ev.get("step") and kind.startswith("step.") or kind == "agent.spawn":
        match = next((s for s in steps if s["id"] == ev.get("step")), None)
        if match:
            ev.setdefault("plain", match["plain"]); ev.setdefault("skill", match.get("skill", ""))
    return ev


def main(argv):
    try:
        outdir, kind = argv[0], argv[1]
        ev = build(kind, argv[2:], load_plan())
        if ev is None: print(f"run_event: unknown type {kind!r}; nothing written"); return 0
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "events.jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    except Exception as e:   # the log must never stop a run
        print(f"run_event: not written ({type(e).__name__})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
