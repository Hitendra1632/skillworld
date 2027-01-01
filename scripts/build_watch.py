#!/usr/bin/env python3
"""Which build files have changed since they were last built?

Build files are build.md, build-*.md and BUILD-PLAN*.md in the repo root. A copy of a file that was already built
(the same content under another name) is not listed again.

  build_watch.py                 list pending build files (exit 0; prints nothing if none)
  build_watch.py --all           list every build file with its status: done, waiting or pending
  build_watch.py --done FILE     record FILE as built at its current content
  build_watch.py --wait FILE     record that FILE waits for the owner's answer; it is listed again when its content changes
"""
import glob
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data", "build_state.json")
WAIT = "waiting:"


def build_files():
    # a set: on a Mac, where capitals do not matter to the disk, two patterns can find the same file
    return sorted({os.path.basename(p) for pat in ("build.md", "build-*.md", "BUILD-PLAN*.md") for p in glob.glob(os.path.join(ROOT, pat))})


def digest(name):
    with open(os.path.join(ROOT, name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load():
    if not os.path.exists(STATE):
        return {}
    with open(STATE) as f:
        return json.load(f)


def status(name, state):
    d = digest(name)
    if d in state.values():
        return "done"
    return "waiting" if state.get(name) == WAIT + d else "pending"


def main(argv):
    state = load()
    if argv[:1] in (["--done"], ["--wait"]):
        for name in argv[1:]:
            if name not in build_files():
                print("not a build file: %s" % name, file=sys.stderr)
                return 1
            state[name] = (WAIT if argv[0] == "--wait" else "") + digest(name)
        with open(STATE, "w") as f:
            json.dump(state, f, indent=2, sort_keys=True)
            f.write("\n")
        return 0
    for name in build_files():
        s = status(name, state)
        if argv[:1] == ["--all"]:
            print("%-8s %s" % (s, name))
        elif s == "pending":
            print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
