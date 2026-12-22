#!/usr/bin/env python3
"""Reference rules for the autopilot-connect skill (autopilots/_connect/SKILL.md): what is already there, what to offer, what to record.

Pure functions, so tests can run them against a fake session. Only names are looked at: tool names, whether a listed command
succeeds, and whether an environment variable is set. Values are never read, stored or printed.
"""


def detected(conn, tools=(), commands_ok=(), env_names=()):
    d = conn["detect"]
    names = [t.lower() for t in tools]
    return (any(p.lower() in t for p in d.get("tool_patterns", []) for t in names)
            or any(c in commands_ok for c in d.get("commands", []))
            or any(e in env_names for e in d.get("env", [])))


def plan(connections, tools=(), commands_ok=(), env_names=(), prefs=None, setting="ask"):
    """Returns {connected, offer, not_available}: lists of connection ids."""
    prefs = prefs or {}
    setting = setting if setting in ("ask", "minimal", "never") else "ask"
    out = {"connected": [], "offer": [], "not_available": []}
    for c in connections:
        cid = c["id"]
        blocked = prefs.get(cid) == "never-ask" and not c["required"]
        if setting == "never" or blocked: out["not_available"].append(cid)
        elif detected(c, tools, commands_ok, env_names): out["connected"].append(cid)
        elif setting == "minimal" and not c["required"]: out["not_available"].append(cid)
        else: out["offer"].append(cid)
    return out


def record(planned, connected_after=()):
    """The `connections` object for autopilot-run.json, after the person answered. Ids only."""
    got = [c for c in planned["offer"] if c in connected_after]
    return {"used": planned["connected"] + got,
            "offered_and_skipped": [c for c in planned["offer"] if c not in got],
            "not_available": list(planned["not_available"])}
