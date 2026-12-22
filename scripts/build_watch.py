#!/usr/bin/env python3
"""Which build files have changed since they were last built?

  build_watch.py                 list pending build files (exit 0; prints nothing if none)
  build_watch.py --done FILE     record FILE as built at its current content
"""
import glob
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "data", "build_state.json")


def build_files():
    names = [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "BUILD-PLAN*.md"))]
    if os.path.exists(os.path.join(ROOT, "build.md")):
        names.append("build.md")
    return sorted(names)


def digest(name):
    with open(os.path.join(ROOT, name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load():
    if not os.path.exists(STATE):
        return {}
    with open(STATE) as f:
        return json.load(f)


def main(argv):
    state = load()
    if argv[:1] == ["--done"]:
        for name in argv[1:]:
            if name not in build_files():
                print("not a build file: %s" % name, file=sys.stderr)
                return 1
            state[name] = digest(name)
        with open(STATE, "w") as f:
            json.dump(state, f, indent=2, sort_keys=True)
            f.write("\n")
        return 0
    for name in build_files():
        if state.get(name) != digest(name):
            print(name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
