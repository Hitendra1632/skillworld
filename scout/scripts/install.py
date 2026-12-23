#!/usr/bin/env python3
"""Skill Scout installer. Installs ONE skill or autopilot from the skillworld index, only after an explicit --yes.

  python3 install.py <name>          show what would be installed (nothing is written)
  python3 install.py <name> --yes    install it
Options: --force (replace an existing folder), --dest <folder> (default ~/.claude/skills), --project (use ./.claude/skills)

Safety: only names found in the index are accepted (excluded skills are not in it); each ZIP's SHA-256 must match the published
checksums.txt; ZIP paths must stay inside their folder; an existing folder is never overwritten without --force; nothing outside the
skills folder is written; nothing from the installed skill is ever executed. A skill the person has made their own (it has a
.native/ folder) keeps their changes: they are carried into the new copy and SKILL.md is rebuilt from them. Standard library only.
"""
import argparse, hashlib, importlib, io, json, os, re, shutil, stat, sys, tempfile, time, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.environ.get("SCOUT_INDEX") or os.path.join(HERE, "..", "index", "scout-index.json")
NAME_OK = re.compile(r"^[a-z0-9][a-z0-9._-]*$")


class Refused(Exception):
    pass


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read()


def read_bytes(p):
    try:
        with open(p, "rb") as f: return f.read()
    except OSError:
        return b""


def load_tool(dest_root):
    """merge.py and review.py of the already installed Native skills tool, or None."""
    for root in (dest_root, os.path.join(os.path.expanduser("~"), ".claude", "skills")):
        tool = os.path.join(root, "skillworld-native", "scripts")
        if all(os.path.isfile(os.path.join(tool, n)) for n in ("merge.py", "review.py")):
            sys.path.insert(0, tool)
            old = sys.dont_write_bytecode
            sys.dont_write_bytecode = True
            try:
                return importlib.import_module("merge"), importlib.import_module("review")
            finally:
                sys.dont_write_bytecode = old; sys.path.remove(tool)
    return None


def keep_native(old, new, name, dest_root):
    """Carry the person's own changes (.native/) from the installed folder into the new copy and rebuild SKILL.md."""
    shutil.rmtree(os.path.join(new, ".native"), ignore_errors=True)
    mine = os.path.join(old, ".native")
    if not os.path.isdir(mine): return
    nd = os.path.join(new, ".native")
    shutil.copytree(mine, nd, symlinks=True)
    upstream = read_bytes(os.path.join(new, "SKILL.md"))
    sha = hashlib.sha256(upstream).hexdigest()
    os.makedirs(os.path.join(nd, "upstream"), exist_ok=True)
    with open(os.path.join(nd, "upstream", "SKILL.md"), "wb") as f: f.write(upstream)
    try: info = json.loads(read_bytes(os.path.join(nd, "upstream.json")).decode("utf-8"))
    except ValueError: info = {}
    info.update(slug=info.get("slug") or name, source_hash=sha, installed=time.strftime("%Y-%m-%d"))
    with open(os.path.join(nd, "upstream.json"), "w") as f: json.dump(info, f, indent=1)
    overlay = read_bytes(os.path.join(nd, "overlay.md")).decode("utf-8", "replace")
    if info.get("reverted"):
        print(f"  {name} stays the catalogue version; your changes are saved in .native")
        return
    try:
        tool = load_tool(dest_root)
        if tool is None: raise RuntimeError("the Native skills tool is not installed")
        merge, review = tool
        good, red = review.safe_overlay(overlay, upstream.decode("utf-8"))  # unsafe changes are never built in
        text, conflicts = merge.merge(upstream.decode("utf-8"), good, info["slug"], sha)
        with open(os.path.join(new, "SKILL.md"), "wb") as f: f.write(text.encode("utf-8"))
        print(f"  kept your own changes to {name}")
        if conflicts or red: print(f"  {len(conflicts) + len(red)} of your changes no longer fit. Nothing was deleted. Run: skillworld native rebuild {name}")
    except Exception as ex:
        if "native:change" in overlay:
            shutil.copyfile(os.path.join(old, "SKILL.md"), os.path.join(new, "SKILL.md"))
            print(f"  kept your tailored {name}/SKILL.md ({ex}). Run: skillworld native rebuild {name}")


def safe_extract(zbytes, dest_root, force):
    """Extract each top-level folder of the ZIP into dest_root. Returns the folder names installed or skipped."""
    z = zipfile.ZipFile(io.BytesIO(zbytes))
    tops = set()
    for info in z.infolist():
        n = info.filename
        if n.startswith("/") or re.match(r"^[A-Za-z]:", n) or ".." in n.replace("\\", "/").split("/"):
            raise Refused(f"unsafe path inside the ZIP: {n}")
        if stat.S_ISLNK(info.external_attr >> 16):
            raise Refused(f"symbolic link inside the ZIP: {n}")
        top = n.split("/")[0]
        if not top or not NAME_OK.match(top): raise Refused(f"unexpected top-level entry in the ZIP: {n}")
        tops.add(top)
    done, skipped = [], []
    os.makedirs(dest_root, exist_ok=True)
    real_root = os.path.realpath(dest_root)
    for top in sorted(tops):
        target = os.path.join(dest_root, top)
        if os.path.exists(target) and not force:
            skipped.append(top); continue
        stage = tempfile.mkdtemp(prefix="scout-")
        try:
            for info in z.infolist():
                if info.filename.split("/")[0] != top: continue
                out = os.path.realpath(os.path.join(stage, info.filename))
                if not out.startswith(os.path.realpath(stage) + os.sep) and out != os.path.realpath(stage): raise Refused("path escapes the folder")
                if info.is_dir(): os.makedirs(out, exist_ok=True); continue
                os.makedirs(os.path.dirname(out), exist_ok=True)
                with z.open(info) as src, open(out, "wb") as dst: shutil.copyfileobj(src, dst)
            if not os.path.realpath(target).startswith(real_root + os.sep): raise Refused("target is outside the skills folder")
            fresh = os.path.join(stage, top)
            backup = os.path.join(dest_root, f".{top}.before-reinstall")
            # An earlier reinstall that was cut off may have left the only copy of your changes there.
            if os.path.isdir(os.path.join(backup, ".native")) and not os.path.isdir(os.path.join(target, ".native")):
                shutil.rmtree(target, ignore_errors=True)
                os.rename(backup, target)
            keep_native(target, fresh, top, dest_root)
            shutil.rmtree(backup, ignore_errors=True)
            if os.path.exists(target): os.rename(target, backup)
            shutil.move(fresh, target)
            shutil.rmtree(backup, ignore_errors=True)
            done.append(top)
        finally:
            shutil.rmtree(stage, ignore_errors=True)
    return done, skipped


def main(argv=None):
    ap = argparse.ArgumentParser(description="Install one skillworld skill or autopilot after an explicit yes.")
    ap.add_argument("name"); ap.add_argument("--yes", action="store_true"); ap.add_argument("--force", action="store_true")
    ap.add_argument("--dest"); ap.add_argument("--project", action="store_true")
    a = ap.parse_args(argv)
    try:
        data = json.load(open(INDEX))
        base = (os.environ.get("SKILLWORLD_BASE") or data["base"]).rstrip("/")
        if not NAME_OK.match(a.name): raise Refused("that is not a valid name")
        entries = {e["name"]: e for e in data["entries"]}
        e = entries.get(a.name)
        if not e: raise Refused(f"'{a.name}' is not in the skillworld index (it may be excluded or unpackaged)")
        dest = a.dest or (os.path.join(os.getcwd(), ".claude", "skills") if a.project else os.path.join(os.path.expanduser("~"), ".claude", "skills"))
        parts = [("autopilots/autopilot-%s.zip" % e["slug"]), "autopilots/autopilot-judge.zip"] + [entries[s]["slug"] + ".zip" for s in e.get("skills", []) if s in entries] if e["kind"] in ("autopilot", "recipe") else ([("flows/flow-%s.zip" % e["slug"])] + [x + ".zip" for x in e.get("install_items", [])] + ([] if "autopilots/autopilot-judge" in e.get("install_items", []) else ["autopilots/autopilot-judge.zip"]) if e["kind"] == "workflow" else [e["slug"] + ".zip"])
        print(f"Name: {e['name']} ({e['kind']})\nAuthor: {e['author']}\nLicence: {e['license']}\nWhat it does: {e['one_liner']}\nWill be installed into: {dest}\nFiles: {', '.join(parts)}")
        if not a.yes:
            print("\nNothing was installed. Run again with --yes after the person has said yes."); return 2
        sums = {}
        for line in get(base + "/downloads/checksums.txt").decode().splitlines():
            p = line.split()
            if len(p) == 2: sums[p[1]] = p[0]
        installed, skipped = [], []
        for rel in parts:
            want = sums.get(rel)
            if not want: raise Refused(f"{rel} is not in the published checksum list")
            blob = get(base + "/downloads/" + rel)
            got = hashlib.sha256(blob).hexdigest()
            if got != want: raise Refused(f"checksum mismatch for {rel}. Nothing was installed from it.")
            d, s = safe_extract(blob, dest, a.force)
            installed += d; skipped += s
        for n in installed: print(f"  installed {n}")
        for n in skipped: print(f"  skipped {n} (already installed; use --force to replace)")
        print(f"Done: {len(installed)} installed, {len(skipped)} skipped. Start a new session so Claude picks it up.")
        return 0
    except Refused as ex:
        print(f"Refused: {ex}", file=sys.stderr); return 1
    except Exception as ex:
        print(f"Could not install: {ex}. You can download it by hand from https://hitendra1632.github.io/skillworld/", file=sys.stderr); return 1


if __name__ == "__main__":
    sys.exit(main())
