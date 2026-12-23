#!/usr/bin/env python3
"""skillworld native: skills that learn how you work, on your own computer.

  native.py init | observe | profile | tailor [slug|--all] | review [--html|--json]
  native.py accept|reject <id> | rebuild <slug|--all> | check | validate [--all] | status
  native.py revert <slug> [--forget] | export [file] | import <file> | forget --all
  native.py schedule [--at HH:MM] | unschedule | daily
  native.py propose <slug> <file> | score <id> <scores.json> | remember "<what to do>" [--skill <name>]

Nothing is uploaded. The only thing fetched is the public skillworld catalogue.
"""
import calendar
import datetime
import io
import json
import os
import plistlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import webbrowser
import zipfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import merge as M          # noqa: E402
import observe as ob       # noqa: E402
import profile as PR       # noqa: E402
import redact              # noqa: E402
import review as R         # noqa: E402

BASE = "https://hitendra1632.github.io/skillworld"
LABEL = "world.skillworld.native"
CRON_MARK = "# skillworld-native-daily"
PROMPT = "Run /autopilot keep-my-skills-native and print the summary."
OFF = "Native is switched off (SKILLWORLD_NATIVE=off or \"off\": true). Nothing was read or changed."


# ---------------------------------------------------------------- the catalogue

DOWNLOADED = [0]  # bytes fetched by this run, for the progress line


def fetch(rel):
    base = os.environ.get("SKILLWORLD_BASE", BASE).rstrip("/")
    with urllib.request.urlopen(base + "/downloads/" + rel, timeout=30) as r:
        data = r.read(30 * 1024 * 1024 + 1)
    if len(data) > 30 * 1024 * 1024:
        raise ValueError("download too large: " + rel)
    DOWNLOADED[0] += len(data)
    return data


def checksums():
    out = {}
    for line in fetch("checksums.txt").decode("utf-8").splitlines():
        parts = line.split()
        if len(parts) == 2:
            out[parts[1]] = parts[0]
    return out


def zip_for(name, sums):
    """The ZIP the installer used for this installed folder. Conductors (autopilot-*, flow-*) live in subfolders;
    autopilots/<slug>.zip is a different thing (the kit), so it is never used here."""
    rels = [name + ".zip"]
    for prefix, folder in (("autopilot-", "autopilots"), ("flow-", "flows")):
        if name.startswith(prefix):
            rels.append("%s/%s.zip" % (folder, name))
    return next((rel for rel in rels if rel in sums), None)


def skill_files(rel, name, sums):
    """{path inside the skill: bytes} from a checked catalogue zip."""
    import hashlib
    data = fetch(rel)
    if hashlib.sha256(data).hexdigest() != sums[rel]:
        raise ValueError("checksum mismatch for " + rel)
    out = {}
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for item in z.infolist():
            parts = item.filename.split("/")
            if item.is_dir() or parts[0] != name or len(parts) < 2:
                continue
            if any(p in ("", ".", "..", ".native") or "\\" in p for p in parts[1:]):
                raise ValueError("unsafe path inside " + rel)
            out["/".join(parts[1:])] = (z.read(item), item.external_attr >> 16)
    if "SKILL.md" not in out:
        raise ValueError("no SKILL.md in " + rel)
    return out


def replace_folder(folder, files):
    """Swap in new upstream files, keeping .native/. The old copy stays until the new one is in place."""
    parent = os.path.dirname(folder)
    stage = tempfile.mkdtemp(prefix=".native-new-", dir=parent)
    for rel, (data, mode) in files.items():
        path = os.path.join(stage, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
        if mode & 0o111:
            os.chmod(path, 0o755)
    shutil.copytree(os.path.join(folder, ".native"), os.path.join(stage, ".native"))
    old = stage + "-old"
    os.rename(folder, old)
    try:
        os.rename(stage, folder)
    except OSError:
        os.rename(old, folder)
        raise
    shutil.rmtree(old)


def _pinned(name, folder, data, **more):
    path = os.path.join(folder, ".native", "upstream", "SKILL.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    R.set_info(folder, slug=name, source_hash=R.sha(data.decode("utf-8", "replace")), **more)


def update():
    """Bring every tailored skill up to the catalogue. Returns (updated names, problems)."""
    updated, problems = [], []
    try:
        sums = checksums()
    except (OSError, ValueError) as e:
        return updated, ["could not reach the catalogue: %s" % e]
    for name, folder in sorted(R.tailored().items()):
        meta, rel = R.info(folder), zip_for(name, sums)
        if not rel or meta.get("zip_sha256") == sums[rel]:
            continue
        # A copy that never matched the catalogue may not be ours: leave it until it is reinstalled.
        if meta.get("own_copy") == meta.get("source_hash"):
            continue
        try:
            files = skill_files(rel, name, sums)
        except (OSError, ValueError, zipfile.BadZipFile) as e:
            problems.append("%s: %s" % (name, e))
            continue
        new = files["SKILL.md"][0]
        if R.sha(new.decode("utf-8", "replace")) != meta.get("source_hash"):
            replace_folder(folder, files)
            _pinned(name, folder, new, installed=R.now()[:10], zip_sha256=sums[rel])
            R.log(name, "updated")
            updated.append(name)
        else:
            R.set_info(folder, zip_sha256=sums[rel])
        R.rebuild(name)
    return updated, problems


# ---------------------------------------------------------------- commands

def init():
    try:
        sums = checksums()
    except (OSError, ValueError) as e:
        print("Could not reach the skillworld catalogue (%s). Try again when you are online." % e)
        return 1
    ready = R.tailored()
    added = 0
    todo = []
    for name, folder in sorted(R.folders().items()):
        rel = zip_for(name, sums)
        if name == R.SELF or not rel:
            continue
        R.remember_folder(name, folder)
        if name not in ready:
            todo.append((name, folder, rel))
    if todo:
        print("Checking %d installed skills against the catalogue. Each one is downloaded once, "
              "so this can take a while. It is safe to stop (Ctrl+C) and run again." % len(todo), flush=True)
    DOWNLOADED[0] = 0
    for i, (name, folder, rel) in enumerate(todo, 1):
        print("[%d/%d] %s (%.1f MB downloaded so far)" % (i, len(todo), name, DOWNLOADED[0] / 1e6), flush=True)
        with open(os.path.join(folder, "SKILL.md"), "rb") as f:
            have = f.read()
        more = {"installed": R.now()[:10], "skillworld_version": R.now()[:10]}
        try:
            same = skill_files(rel, name, sums)["SKILL.md"][0] == have
        except (OSError, ValueError, zipfile.BadZipFile):
            same = False
        if same:
            more["zip_sha256"] = sums[rel]
        else:
            more["own_copy"] = R.sha(have.decode("utf-8", "replace"))
            print("  note: %s differs from the catalogue, so it is not updated on its own. "
                  "Reinstall it with --force to follow updates." % name)
        _pinned(name, folder, have, **more)
        added += 1
    if todo:
        print("Downloaded %.1f MB." % (DOWNLOADED[0] / 1e6))
        print("Reading your sessions and project files for habits (this stays on your computer)...", flush=True)
    print("%d skills are ready to be made yours (%d new)." % (len(R.tailored()), added))
    if not ob.is_off():
        print("%d new signals." % len(ob.observe()))
        show_profile()
    return 0


def show_profile():
    found = PR.build()
    for r in found:
        print("%-9s [%s] %s (%d)" % (r["state"], r["id"], r["text"], r["count"]))
    if not found:
        print("No rules yet. They appear after you have worked with your skills for a while.")


def tailor_list():
    active = [r for r in PR.build() if r["state"] == "active"]
    print("Writing the changes needs an AI: in Claude Code, say \"tailor my skills\" (the skillworld-native skill).")
    print("It would use these rules: " + (", ".join(r["id"] for r in active) or "none yet"))
    print("Skills it can tailor: " + (", ".join(sorted(R.tailored())) or "none, run: skillworld native init"))


def review(args):
    if "--json" in args:
        print(json.dumps({"waiting": R.view(), "suspicious": R.suspicious()}, indent=1))
        return 0
    if "--html" in args:
        path = R.review_html()
        print("Wrote " + path)
        if not os.environ.get("SKILLWORLD_NATIVE_NO_OPEN"):
            webbrowser.open("file://" + urllib.request.pathname2url(path))
        return 0
    for s in R.suspicious():
        print("\033[31mSuspicious text, not made into a rule: %s\033[0m" % s.get("source", ""))
    items = R.view()
    if not items:
        print("Nothing is waiting.")
    for e in items:
        text = R.describe(e)
        print("\n" + ("\033[31m%s\033[0m" % text if e["type"] == "red" else text))
        if not sys.stdin.isatty():
            continue
        choice = input("[a]ccept / [r]eject / [e]dit / [s]kip: ").strip().lower()[:1]
        try:
            if choice == "a":
                print(R.accept(e["id"]))
            elif choice == "r":
                print(R.reject(e["id"]))
            elif choice == "e":
                edit(e)
        except ValueError as err:
            print(err)
    return 0


def edit(entry):
    if entry["type"] != "change":
        print("Only skill changes can be edited here.")
        return
    fd, path = tempfile.mkstemp(suffix=".md")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(entry["block"] + "\n")
    try:
        subprocess.call(shlex.split(os.environ.get("EDITOR") or "vi") + [path])
        for line in R.propose(entry["skill"], R.read_text(path)):
            print(line)
    finally:
        os.remove(path)


def rebuild(target):
    if ob.is_off():
        print(OFF)
        return 0
    every = target == "--all"
    names = sorted(R.tailored()) if every else [target]
    for name in names:
        if name not in R.tailored():
            print("%s has no native changes. Run: skillworld native init" % name)
            return 1
        conflicts, red = R.rebuild(name, reapply=not every)
        if conflicts or red or not every:
            print("%s rebuilt: %d conflicts, %d red changes left out" % (name, len(conflicts), len(red)))
    if every:
        print("%d skills rebuilt. Conflicts waiting: %d" % (len(names), len(R.waiting("conflict"))))
    return 0


def status():
    used = R.uses() if not ob.is_off() else {}
    hist = R.history()
    print("%-34s %-13s %7s %-16s %s" % ("skill", "upstream", "changes", "corrections 14d", "last judged"))
    for name, folder in sorted(R.tailored().items()):
        n = 0 if R.info(folder).get("reverted") else len(R.blocks(R.read_text(R.overlay_path(folder))))
        c, u = R.rate_14d(name, used)
        judged = [r["ts"][:10] for r in hist if r.get("skill") == name and r.get("event") == "judged"]
        print("%-34s %-13s %7d %-16s %s" % (name, R.info(folder).get("source_hash", "")[:12], n,
                                             "%d in %d uses" % (c, u), judged[-1] if judged else "never"))
    for slug, layer in R.layers().items():
        print("autopilot layer: %s (for version %s)" % (slug, layer.get("source_version", "?")))
    print("Waiting for you: %d changes, %d conflicts." % (
        len(R.waiting()) - len(R.waiting("conflict")), len(R.waiting("conflict"))))
    return 0


def remember(args):
    """A correction the person asked to keep. It counts twice, because they said so."""
    if ob.is_off():
        print(OFF)
        return 0
    skill = ""
    if "--skill" in args:
        i = args.index("--skill")
        skill, args = args[i + 1], args[:i] + args[i + 2:]
    text = " ".join(args)
    if ob.SUSPICIOUS.search(text):
        print("That asks for an unsafe change, so it is not kept as a rule.")
        return 1
    found = ob.extract(text)
    if not found:
        print("No built-in rule matches. Add your own line to %s, such as:\n- [my-rule] what to do" % PR.profile_path())
        return 1
    stamp = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    project = os.path.basename(os.getcwd())
    os.makedirs(ob.state_dir(), mode=0o700, exist_ok=True)
    with open(ob.signals_path(), "a", encoding="utf-8") as f:
        for rule, against in found:
            for n in (1, 2):
                s = ob._signal("correction", "You asked me to remember: %s %s" % ("not" if against else "", rule), "live",
                               project, stamp, "live-%s-%d" % (stamp, n), rule=rule, against=against, skill=skill)
                f.write(json.dumps(s, sort_keys=True) + "\n")
    PR.build()
    print("Remembered: " + ", ".join(("not " if a else "") + r for r, a in found))
    return 0


# ---------------------------------------------------------------- export, import, forget

def export(path=None):
    path = path or "skillworld-native-%s.zip" % R.now()[:10]
    lines = ["- [%s] %s" % (r["id"], r["text"]) for r in PR.build() if r["state"] == "active"]
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("profile.md", redact.redact("\n".join(lines)) + "\n")
        for name, folder in sorted(R.tailored().items()):
            text = R.read_text(R.overlay_path(folder))
            if text.strip():
                z.writestr("overlays/%s.md" % name, redact.redact(text))
        for slug, layer in R.layers().items():
            z.writestr("autopilots/%s.json" % slug, redact.redact(json.dumps(layer, indent=1)))
    print("Saved %s. Look inside before you share it." % path)
    return 0


def import_(path):
    """Everything arrives as candidate rules and proposed changes. Nothing is applied."""
    with zipfile.ZipFile(path) as z:
        for item in z.infolist():
            if item.file_size > 200000:
                continue
            m = re.match(r"^(?:(profile\.md)|overlays/([\w.\-]+)\.md|autopilots/([\w.\-]+)\.json)$", item.filename)
            if not m:
                continue
            text = z.read(item).decode("utf-8", "replace")
            if m.group(1):
                have = {s.get("session") for s in ob.read_signals()}
                os.makedirs(ob.state_dir(), mode=0o700, exist_ok=True)
                with open(ob.signals_path(), "a", encoding="utf-8") as f:
                    for rule in re.findall(r"^- \[([\w.\-]+)\]", text, re.M):
                        if rule in ob.RULES and "import-" + rule not in have:
                            f.write(json.dumps(ob._signal("convention", "Imported: " + rule, "import", "", R.now(),
                                                          "import-" + rule, rule=rule), sort_keys=True) + "\n")
                            print("candidate rule: " + rule)
            else:
                for line in R.propose(m.group(2) or m.group(3), text, imported=True):
                    print(line)
    PR.build()
    print("Nothing was applied. Look at the changes with: skillworld native review")
    return 0


def forget(args):
    if "--all" not in args:
        print("Use: forget --all")
        return 1
    if not said_yes("Delete everything Native has learned and every change to your skills?", args):
        print("Nothing was deleted.")
        return 0
    for name, folder in R.tailored().items():
        R.revert(name, forget=True)
    unschedule()
    shutil.rmtree(ob.state_dir(), ignore_errors=True)
    print("Forgotten. Your skills are the catalogue versions again.")
    return 0


# ---------------------------------------------------------------- daily

def local_day(ts):
    """The local date (YYYY-MM-DD) of a stored UTC timestamp, or "" if it is not one."""
    try:
        return datetime.date.fromtimestamp(calendar.timegm(time.strptime(ts, "%Y-%m-%dT%H:%M:%SZ"))).isoformat()
    except (TypeError, ValueError, OverflowError, OSError):
        return ""

def daily():
    if ob.is_off():
        print(OFF)
        return 0
    updated, problems = update()
    for name in sorted(R.tailored()):
        R.rebuild(name)
    R.check_layers()
    new = ob.observe()
    found = PR.build()
    rolled = R.rollbacks()
    today = datetime.date.today().isoformat()
    rows = [r for r in R.history() if local_day(r.get("ts", "")) == today]
    pick = lambda event: sorted({r.get("change") or r.get("skill") for r in rows if r.get("event") == event})
    conflicts = R.waiting("conflict")
    week = {}
    for s in ob.read_signals():
        if s.get("rule") and not s.get("against") and str(s.get("ts", "")) >= R.ago(7):
            week[s["rule"]] = week.get(s["rule"], 0) + 1
    top = sorted((r for r in found if r["state"] == "active" and r["id"] in week), key=lambda r: -week[r["id"]])[:3]
    sections = [
        ("Updated from the catalogue", pick("updated") or updated),
        ("Proposed", pick("proposed")),
        ("Applied on their own", pick("auto-applied")),
        ("Applied with your yes", pick("accepted")),
        ("Rolled back", sorted(set(pick("rolled-back")) | set(rolled))),
        ("Conflicts waiting: %d" % len(conflicts), ["%s: %s" % (c["id"], "; ".join(c.get("reasons", []))) for c in conflicts]),
        ("Top rules this week", [r["text"] for r in top]),
        ("Problems", problems),
    ]
    text = "# Native report %s\n" % today
    for title, items in sections:
        text += "\n## %s\n\n%s\n" % (title, "\n".join("- %s" % i for i in items) or "- none")
    path = R.state("reports", today + ".md")
    R.write_text(path, "\n".join(redact.redact(line) for line in text.split("\n")))
    n = len(R.waiting())
    summary = "Native: %d updated, %d waiting for you (%d conflicts), %d rolled back, %d new signals." % (
        len(updated), n, len(conflicts), len(rolled), len(new))
    print(summary)
    print("Report: " + path)
    if ob.load_config().get("notify") is True and sys.platform == "darwin":
        subprocess.call(["osascript", "-e", "display notification %s with title \"skillworld\"" % json.dumps(summary)])
    return 0


# ---------------------------------------------------------------- scheduling

def said_yes(question, args=()):
    if "--yes" in args:
        return True
    try:
        return input(question + " (yes/no): ").strip().lower() in ("y", "yes")
    except EOFError:
        return False


def may_load():
    """Only talk to launchd or cron for the real home folder, so a test can never schedule anything."""
    if os.environ.get("SKILLWORLD_NATIVE_NO_LOAD"):
        return False
    try:
        import pwd
        return os.path.realpath(pwd.getpwuid(os.getuid()).pw_dir) == os.path.realpath(ob.home())
    except (ImportError, KeyError):
        return False


def plist_path():
    return os.path.join(ob.home(), "Library", "LaunchAgents", LABEL + ".plist")


def _crontab(line=None):
    have = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    lines = [l for l in have.stdout.splitlines() if CRON_MARK not in l]
    subprocess.run(["crontab", "-"], input="\n".join(lines + ([line] if line else [])) + "\n", text=True, check=True)


def schedule(args, platform=None):
    platform = platform or sys.platform
    at = args[args.index("--at") + 1] if "--at" in args and args.index("--at") + 1 < len(args) else "03:30"
    m = re.match(r"^([01]?\d|2[0-3]):([0-5]\d)$", at)
    if not m:
        print("Give the time as HH:MM, for example --at 03:30")
        return 1
    hour, minute = int(m.group(1)), int(m.group(2))
    print("If you would rather use Claude's own scheduled tasks, use this prompt: " + PROMPT)
    if platform.startswith("win"):
        print("On Windows run: install.ps1 -Native -Schedule")
        return 0
    if not said_yes("Run Native every day at %02d:%02d on this computer?" % (hour, minute), args):
        print("Nothing was scheduled.")
        return 0
    tool = os.path.abspath(__file__)
    os.makedirs(ob.state_dir(), mode=0o700, exist_ok=True)
    log = R.state("daily.log")
    if platform == "darwin":
        plist = {"Label": LABEL, "ProgramArguments": [sys.executable, tool, "daily"],
                 "StartCalendarInterval": {"Hour": hour, "Minute": minute},
                 "StandardOutPath": log, "StandardErrorPath": log}
        os.makedirs(os.path.dirname(plist_path()), exist_ok=True)
        with open(plist_path(), "wb") as f:
            plistlib.dump(plist, f)
        if may_load():
            subprocess.call(["launchctl", "unload", plist_path()], stderr=subprocess.DEVNULL)
            if subprocess.call(["launchctl", "load", "-w", plist_path()]):
                print("Saved %s, but launchd did not load it." % plist_path())
                return 1
        print("Scheduled. Undo with: skillworld native unschedule")
        return 0
    line = "%d %d * * * %s %s daily >> %s 2>&1 %s" % (
        minute, hour, shlex.quote(sys.executable), shlex.quote(tool), shlex.quote(log), CRON_MARK)
    R.write_text(R.state("crontab.txt"), line + "\n")
    if may_load():
        _crontab(line)
    print("Scheduled with this crontab line. Undo with: skillworld native unschedule\n" + line)
    return 0


def unschedule(platform=None):
    platform = platform or sys.platform
    if platform == "darwin" and os.path.exists(plist_path()):
        if may_load():
            subprocess.call(["launchctl", "unload", "-w", plist_path()], stderr=subprocess.DEVNULL)
        os.remove(plist_path())
        print("The daily run is removed.")
    elif os.path.exists(R.state("crontab.txt")):
        if may_load():
            _crontab()
        os.remove(R.state("crontab.txt"))
        print("The daily run is removed.")
    elif platform.startswith("win"):
        print("On Windows run: install.ps1 -Unschedule")
    else:
        print("No daily run was set up.")
    return 0


# ---------------------------------------------------------------- entry point

def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    need = {"accept": 1, "reject": 1, "rebuild": 1, "revert": 1, "import": 1, "propose": 2, "score": 2, "remember": 1}
    if len(args) < need.get(cmd, 0):
        print(__doc__)
        return 1
    if cmd == "init":
        return init()
    if cmd == "observe":
        print(OFF if ob.is_off() else "%d new signals" % len(ob.observe()))
    elif cmd == "profile":
        print(OFF) if ob.is_off() else show_profile()
    elif cmd == "tailor":
        print(OFF) if ob.is_off() else tailor_list()
    elif cmd == "review":
        return review(args)
    elif cmd == "propose":
        for line in R.propose(args[0], R.read_text(args[1])):
            print(line)
    elif cmd == "score":
        data = R.read_json(args[1], {}) or R.read_json(args[1], [])
        print(R.score(args[0], data.get("tasks", []) if isinstance(data, dict) else data))
    elif cmd in ("accept", "reject"):
        print(getattr(R, cmd)(args[0]))
    elif cmd == "rebuild":
        return rebuild(args[0])
    elif cmd == "check":
        wrong = R.check()
        for name in wrong:
            print("differs: %s (run: skillworld native rebuild %s)" % (name, name))
        print("%d of %d skills match their catalogue copy plus your changes." % (
            len(R.tailored()) - len(wrong), len(R.tailored())))
        return 1 if wrong else 0
    elif cmd == "validate":
        bad = R.validate_all()
        if args and args[0] != "--all":
            bad = {k: v for k, v in bad.items() if k.split(":")[0] in (args[0], "autopilot " + args[0])}
        for where, why in bad.items():
            print("BLOCKED %s: %s" % (where, "; ".join(why)))
        print("%d changes break a safety rule." % len(bad))
        return 1 if bad else 0
    elif cmd == "status":
        return status()
    elif cmd == "revert":
        R.revert(args[0], forget="--forget" in args)
        print("%s is the catalogue version again." % args[0])
    elif cmd == "export":
        return export(args[0] if args else None)
    elif cmd == "import":
        return import_(args[0])
    elif cmd == "forget":
        return forget(args)
    elif cmd == "schedule":
        return schedule(args)
    elif cmd == "unschedule":
        return unschedule()
    elif cmd == "daily":
        return daily()
    elif cmd == "remember":
        return remember(args)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        print("Error: %s" % error)
        sys.exit(1)
