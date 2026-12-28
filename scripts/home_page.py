"""The home page (build-new-website.md): say what you need, see the job, copy the words. Then the story and everything skillworld can do.

build_site.py calls home_body(). Wording is in site_src/simple.json ("words" and "goals"); every number comes from data/.
Drawings are symbols, used many times, coloured by site_src/home.css.
"""
import html, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_portable as BP  # noqa: E402
import simple_pages as SP  # noqa: E402
E = html.escape
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

FIRST_JOB = "find-a-job"
TRY = [("Find a job", "find-a-job"), ("Launch my product", "launch-a-product"), ("Get paid", "chase-unpaid-invoices"), ("Plan my week", "plan-my-week"), ("Fix a bug", "bug-to-fix-with-tests"), ("Clean messy data", "clean-a-messy-dataset")]
HOME_GOALS = ["zero-to-launch", "land-a-new-job", "run-an-online-shop", "home-life-in-order", "first-ten-customers"]
REPO = "https://github.com/Hitendra1632/skillworld"
OPEN = [("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/new"), ("Gemini", "https://gemini.google.com/app")]
AIS = [("claude", "Claude", "claude"), ("chatgpt", "ChatGPT", ""), ("gemini", "Gemini", "gemini"), ("other", "Another AI", "other")]

_stack = lambda x, n: "".join(f'<path d="M{x - 17} {72 - 12 * i}v7q0 6 17 6t17-6v-7"/><ellipse cx="{x}" cy="{72 - 12 * i}" rx="17" ry="6"/>' for i in range(n))
# Line drawings on a card, 120 x 100
PICS = {
    "case": '<path d="M28 40h64v38H28zM47 40v-9q0-5 5-5h16q5 0 5 5v9M28 57h24M68 57h24M52 51h16v11H52z"/>',
    "sign": '<path d="M30 16h42v66H30zM38 29h26M38 38h26M38 47h15M38 68q5-10 8 0t8-1 9-2M94 16Q70 32 65 66M94 16q5 26-26 38M80 30l2 9M74 38l1 10"/>',
    "rocket": '<path d="M60 10c14 13 17 34 11 55H49C43 44 46 23 60 10zM49 50L36 72h14M71 50l13 22H70M51 24q9-6 18 0M54 72l6 17 6-17M60 72v8"/><circle cx="60" cy="40" r="6.5"/>',
    "paid": '<path d="M59 78H28V14h42v34M36 27h26M36 36h26M36 45h15"/><circle cx="78" cy="66" r="14"/><path d="M71 66l5 6 10-11"/>',
    "calendar": '<path d="M30 24h60v56H30zM30 40h60M44 17v13M76 17v13"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.5"/>' for y in (50, 60, 70) for x in (42, 51, 60, 69, 78)) + '<circle cx="60" cy="60" r="6"/>',
    "compass": '<circle cx="60" cy="52" r="33"/><circle cx="60" cy="52" r="27"/><path d="M60 13v8M60 83v8M21 52h8M91 52h8M73 34L65 57 47 70l8-23zM65 57l-10-10"/>',
    "shop": '<path d="M34 46v34h52V46M31 24h58l7 18q-7 9-14 0-8 9-15 0-7 9-14 0-8 9-15 0-7 9-14 0zM45 24l-6 18M58 24l-4 18M71 24l-3 18M44 80V57h13v23M66 57h13v12H66z"/>',
    "coins": _stack(42, 4) + _stack(80, 2) + '<path d="M80 22v18M71 31h18M74 25l12 12M86 25L74 37"/>',
    "idea": '<path d="M46 62a22 22 0 1 1 28 0q-5 5-5 11H51q0-6-5-11zM51 79h18M54 85h12M60 5v-1M28 18l5 5M92 18l-5 5M20 42h7M93 42h7"/>',
    "tag": '<path d="M30 30h30l34 34-26 26-38-34z"/><circle cx="42" cy="42" r="4.5"/>',
    "palette": '<path d="M60 16c-24 0-40 15-40 34s15 34 34 34c8 0 9-6 6-11s0-10 7-10h12c12 0 18-7 18-17C97 28 82 16 60 16z"/><circle cx="42" cy="36" r="5"/><circle cx="62" cy="30" r="5"/><circle cx="80" cy="42" r="5"/><circle cx="36" cy="54" r="5"/>',
    "page": '<path d="M24 20h72v58H24zM24 33h72M34 44h26M34 53h20M34 62h24M70 44h16v22H70z"/>',
    "ticks": '<path d="M34 16h52v68H34zM43 32l4 4 7-8M61 33h16M43 50l4 4 7-8M61 51h16M43 68l4 4 7-8M61 69h16"/>',
    "growth": '<path d="M24 82h74M32 82V62h12v20M52 82V48h12v34M72 82V32h12v50M30 46L50 32l12 6 26-24M78 13h11v11"/>',
    "people": '<circle cx="60" cy="34" r="13"/><path d="M36 80q0-26 24-26t24 26zM30 44a9 9 0 1 1 8-14M90 44a9 9 0 1 0-8-14M20 74q0-16 14-19M100 74q0-16-14-19"/>',
    "mail": '<path d="M24 26h72v50H24zM24 28l36 28 36-28M24 76l26-27M96 76L70 49"/>',
    "speech": '<path d="M26 22h54q8 0 8 8v26q0 8-8 8H54L38 80V64H26q-8 0-8-8V30q0-8 8-8zM34 38h38M34 48h26"/>',
    "loop": '<path d="M92 50a32 32 0 1 1-10-23M84 12v17H67M48 52l9 9 17-20"/>',
    "doc": '<path d="M34 14h36l18 18v52H34zM70 14v18h18M44 44h32M44 54h32M44 64h20"/>',
    "sheet": '<path d="M24 22h72v56H24zM24 36h72M24 50h72M24 64h72M48 22v56M72 22v56"/>',
    "code": '<path d="M24 20h72v60H24zM24 32h72M50 46L38 56l12 10M70 46l12 10-12 10M64 42l-8 28"/>',
    "shield": '<path d="M60 12l32 12v22c0 20-14 32-32 40-18-8-32-20-32-40V24zM46 48l10 11 19-22"/>',
    "video": '<path d="M22 24h76v52H22zM52 38l20 12-20 12zM22 34h10M22 45h10M22 56h10M22 67h10M88 34h10M88 45h10M88 56h10M88 67h10"/>',
    "scales": '<path d="M60 14v66M42 82h36M28 28h64M28 28L16 56h24zM92 28L80 56h24zM16 56q2 10 12 10t12-10M80 56q2 10 12 10t12-10"/>',
    "cap": '<path d="M60 20l42 18-42 18-42-18zM36 47v18q24 14 48 0V47M102 38v24M98 62h8v10h-8z"/>',
    "mic": '<path d="M60 12q12 0 12 12v24q0 12-12 12t-12-12V24q0-12 12-12zM36 44v6q0 22 24 22t24-22v-6M60 72v14M46 86h28M48 32h10M48 42h10"/>',
    "meal": '<path d="M26 46h68q0 34-34 34T26 46zM18 46h84M46 34q-6-6 0-12t0-12M60 34q-6-6 0-12t0-12M74 34q-6-6 0-12t0-12"/>',
    "phone": '<path d="M42 10h36q6 0 6 6v68q0 6-6 6H42q-6 0-6-6V16q0-6 6-6zM36 22h48M36 76h48M46 34h28M46 44h28M46 54h18"/><circle cx="60" cy="83" r="2.5"/>',
    "robot": '<path d="M34 30h52q8 0 8 8v24q0 8-8 8H34q-8 0-8-8V38q0-8 8-8zM60 30V16M44 70v12M76 70v12M36 82h48M20 44v14M100 44v14M50 60h20"/><circle cx="60" cy="13" r="3.5"/><circle cx="46" cy="47" r="5"/><circle cx="74" cy="47" r="5"/>',
    "post": '<path d="M24 24h42v30H24zM54 40h42v38H54zM32 34h26M32 43h14M62 52h26M62 61h26M62 70h16"/>',
    "star": '<path d="M60 14l11 25 27 3-20 18 6 27-24-14-24 14 6-27-20-18 27-3z"/>',
}


def _bar(x, y, w, h=5, c="soft"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2:g}" class="{c}"/>'


# Pictures of the results, 100 x 74. Classes: o = outline, k = dark, soft, g = gold, pale
GETS = {
    "page": '<rect x="8" y="8" width="84" height="58" rx="5" class="o"/><rect x="8" y="8" width="84" height="12" rx="4" class="k"/>' + _bar(18, 28, 34, 7, "k") + _bar(18, 40, 28) + _bar(18, 50, 20, 9, "g") + '<rect x="60" y="28" width="24" height="30" rx="3" class="pale"/>',
    "list": '<rect x="18" y="6" width="64" height="62" rx="5" class="o"/>' + "".join(f'<circle cx="29" cy="{y}" r="4.5" class="g"/>' + _bar(39, y - 2, 36) for y in (19, 33, 47, 61)),
    "letter": '<rect x="10" y="14" width="80" height="50" rx="5" class="o"/><path d="M12 18l38 28 38-28" class="l"/><circle cx="86" cy="16" r="10" class="g"/>',
    "sheet": '<rect x="10" y="10" width="80" height="56" rx="4" class="o"/><rect x="10" y="10" width="80" height="12" rx="3" class="soft"/><rect x="66" y="38" width="22" height="10" class="pale"/><path d="M36 10v56M64 10v56M10 36h80M10 50h80" class="l thin"/>',
    "doc": '<rect x="24" y="4" width="52" height="66" rx="4" class="o"/>' + _bar(33, 16, 32, 6, "k") + _bar(33, 28, 34) + _bar(33, 37, 30) + _bar(33, 46, 34) + _bar(33, 57, 18, 5, "g"),
    "post": '<rect x="12" y="8" width="76" height="58" rx="9" class="o"/><circle cx="26" cy="23" r="7" class="g"/>' + _bar(38, 20, 34) + _bar(22, 36, 56) + _bar(22, 46, 44) + '<path d="M24 57h8M42 57h8M60 57h8" class="l"/>',
    "cal": '<rect x="14" y="12" width="72" height="54" rx="5" class="o"/><rect x="14" y="12" width="72" height="13" rx="4" class="g"/>' + "".join(f'<rect x="{21 + 15 * i}" y="{31 + 11 * r}" width="10" height="7" rx="2" class="{"k" if (i, r) in ((0, 0), (3, 0), (2, 1), (1, 2)) else "soft"}"/>' for r in range(3) for i in range(4)),
    "talk": '<path d="M12 12h60q8 0 8 8v24q0 8-8 8H36L22 66V52h-10z" class="o"/>' + _bar(22, 24, 42) + _bar(22, 35, 30, 5, "g"),
    "video": '<rect x="8" y="10" width="84" height="54" rx="6" class="o"/><path d="M42 25l22 12-22 12z" class="g"/>' + _bar(18, 56, 64, 4),
    "code": '<rect x="10" y="8" width="80" height="58" rx="5" class="o"/><rect x="10" y="8" width="80" height="12" rx="4" class="k"/><path d="M34 32l-9 9 9 9M66 32l9 9-9 9" class="l"/><path d="M55 30l-9 23" class="t"/>',
    "check": '<rect x="20" y="6" width="60" height="62" rx="5" class="o"/>' + "".join(f'<path d="M28 {y}l4 4 7-8" class="t"/>' + _bar(46, y - 2, 28) for y in (20, 36, 52)),
}


def _rays():
    out = ""
    for i in range(48):
        a = math.radians(i * 7.5); r1, r2 = 59, 68 if i % 2 == 0 else 76
        out += f"M{95 + r1 * math.cos(a):.1f} {188 + r1 * math.sin(a):.1f}L{95 + r2 * math.cos(a):.1f} {188 + r2 * math.sin(a):.1f}"
    return out


def _seal():
    pts = []
    for i in range(40):
        a = math.radians(i * 9 - 90 + 9); r = 52 if i % 2 else 58
        pts.append(f"{75 + r * math.cos(a):.1f} {62 + r * math.sin(a):.1f}")
    return "M" + "L".join(pts) + "Z"


def sprite():
    """Every drawing once; the page uses them by name."""
    syms = (f'<symbol id="frame" viewBox="0 0 190 300" preserveAspectRatio="none"><rect x="7" y="7" width="176" height="286" rx="9" stroke-width="2.2"/>'
            '<path d="M26 14h138v12h12v248h-12v12H26v-12H14V26h12zM14 14l12 12M176 14l-12 12M14 286l12-12M176 286l-12-12"/><circle cx="95" cy="188" r="56"/><circle cx="95" cy="188" r="52.5" stroke-width=".8"/>'
            f'<path stroke-width="1.1" d="{_rays()}"/><path d="M45 104h40M105 104h40"/><path d="M95 97l7 7-7 7-7-7z" class="gem"/></symbol>'
            '<symbol id="frame-s" viewBox="0 0 132 176"><rect x="5" y="5" width="122" height="166" rx="8" stroke-width="1.8"/><path d="M19 10h94v9h9v138h-9v9H19v-9h-9V19h9z"/></symbol>'
            '<symbol id="dot" viewBox="0 0 30 30"><circle cx="15" cy="15" r="8.5" class="ring"/></symbol>'
            '<symbol id="dia" viewBox="0 0 30 30"><path d="M15 1l14 14-14 14L1 15z" class="ring thin"/><path d="M15 8l7 7-7 7-7-7z" class="gem"/></symbol>'
            '<symbol id="tick" viewBox="0 0 22 22"><path d="M4 11.5l5 5L18.5 6"/></symbol>'
            f'<symbol id="seal" viewBox="0 0 150 150"><path d="M52 92L38 146l24-12 13 14 13-14 24 12-14-54z" class="rib"/><path d="{_seal()}" fill="url(#se)"/><circle cx="75" cy="62" r="42" class="in"/><path d="M56 63l13 13 26-29" class="tk"/></symbol>')
    syms += "".join(f'<symbol id="p-{k}" viewBox="0 0 120 100">{v}</symbol>' for k, v in PICS.items())
    syms += "".join(f'<symbol id="g-{k}" viewBox="0 0 100 74">{v}</symbol>' for k, v in GETS.items())
    stop = lambda *xs: "".join(f'<stop offset="{o}" class="{c}"/>' for o, c in xs)
    return ('<svg width="0" height="0" class="sprite" aria-hidden="true"><defs>'
            f'<linearGradient id="mt" gradientUnits="userSpaceOnUse" x1="10" y1="0" x2="110" y2="100">{stop((0, "s1"), (.3, "s2"), (.55, "s1"), (.8, "s2"), (1, "s3"))}</linearGradient>'
            f'<linearGradient id="fr" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="190" y2="300">{stop((0, "s2"), (.25, "s3"), (.5, "s2"), (.78, "s3"), (1, "s1"))}</linearGradient>'
            f'<linearGradient id="se" x1="0" y1="0" x2="1" y2="1">{stop((0, "s2"), (1, "s4"))}</linearGradient>'
            '<pattern id="sc" width="64" height="32" patternUnits="userSpaceOnUse"><path class="scale" d="M0 32a32 32 0 0 1 64 0M10 32a22 22 0 0 1 44 0M20 32a12 12 0 0 1 24 0M-32 16a32 32 0 0 1 64 0M-22 16a22 22 0 0 1 44 0M-12 16a12 12 0 0 1 24 0M32 16a32 32 0 0 1 64 0M42 16a22 22 0 0 1 44 0M52 16a12 12 0 0 1 24 0"/></pattern>'
            f'{syms}</defs></svg>')


use = lambda i, cls: f'<svg class="{cls}" aria-hidden="true"><use href="#{i}"/></svg>'
minutes = lambda t: re.sub(r"\bmin\b", "minutes", t).replace("then a weekly loop", "then a little each week")


def problems(slug, w, r):
    """Where the plain wording no longer matches the job's own file."""
    out = []
    if [q[0] for q in w["questions"]] != [i["name"] for i in r["inputs"][:3]]: out.append("questions are not the job's first three")
    order = [s["id"] for s in r["steps"]]; used = [s for ids, _ in w["work"] for s in ids]
    if [s for s in used if s not in order]: out.append("work names a step the job does not have")
    firsts = [order.index(ids[0]) for ids, _ in w["work"] if ids[0] in order]
    if firsts != sorted(firsts): out.append("work is not in the job's order")
    if [c for c, _ in w["checks"] if c not in {d["id"] for d in r["done_when"]}] or len(w["checks"]) != 3: out.append("checks do not match")
    if [f for f, _, _ in w["gets"] if f not in r["outputs"]]: out.append("gets names a file the job does not make")
    nxt = (r.get("next") or [None])[0]
    if bool(nxt) != bool(w["next"]) or (nxt and nxt["autopilot"] != w["next"][0]): out.append("the next job does not match")
    return [f"{slug}: {p}" for p in out]


PLAIN = {"autopilot": "job", "workflow": "plan", "orchestration": "plan", "agent": "helper", "llm": "AI", "prompt": "message", "verifier": "check", "skill": "guide", "judge": "check", "plugin": "add-on",
         "zip": "file", "powershell": "command line", "start line": "first message", "slash command": "command", "run": "do", "repo": "project", "repository": "project", "catalogue": "list", "terminal": "command line"}


def tame(t):
    """The job's own words, with engineer words swapped for plain ones."""
    def swap(m):
        w = m.group(0).lower().replace("plug-in", "plugin"); one = w if w in PLAIN else w[:-1]
        new = PLAIN.get(one, "job") + ("s" if w != one and one not in ("run", "llm") else "")
        return new.capitalize() if m.group(0)[0].isupper() else new
    for rx in (SP.BANNED, SP.BANNED_NEW): t = rx.sub(swap, t)
    return t


def fallback(r):
    """Wording taken from the job's own file, for a new job nobody has worded yet or one that changed. True, only less polished."""
    one = lambda t: tame(re.split(r"(?<=[.?!]) ", BP.neutral(t).strip())[0])
    steps = r["steps"]; pick = steps if len(steps) <= 5 else [steps[round(i * (len(steps) - 1) / 4)] for i in range(5)]
    name = lambda f: tame(f.strip("/").rsplit(".", 1)[0].replace("-", " ").replace("_", " ").capitalize())
    nxt = (r.get("next") or [None])[0]
    titles = {x["slug"]: x["title"] for x in J("data/autopilots.json")}; done = J("site_src/simple.json")["words"]
    return dict(card=tame(r["title"]), pic="ticks", ask="Help me with this", questions=[[i["name"], one(i["ask"])] for i in r["inputs"][:3]], work=[[[s["id"]], tame(s["plain"])] for s in pick],
                checks=[[c["id"], one(c["check"])] for c in r["done_when"][:3]], gets=[[f, "sheet" if f.endswith((".csv", ".xlsx")) else "doc", name(f)] for f in r["outputs"][:4]],
                next=[nxt["autopilot"], done.get(nxt["autopilot"], {}).get("card") or tame(titles[nxt["autopilot"]]), one(nxt["why"])] if nxt else None, asks_first=True, unworded=True)


_WORDS = {}


def all_words(jobs=None):
    """{slug: wording}. Hand-written wording is used only while it still matches the job's file."""
    if jobs is None and _WORDS: return _WORDS
    mine = J("site_src/simple.json")["words"]; out = {}
    for r in jobs if jobs is not None else J("data/autopilots.json"):
        s = r["slug"]; out[s] = mine[s] if s in mine and not problems(s, mine[s], r) else fallback(r)
    if jobs is None: _WORDS.update(out)
    return out


def first_question(r):
    return BP.neutral(r["inputs"][0]["ask"])


def leaves(w):
    """What we can promise at the end. A few jobs can publish or build something, but only after a yes."""
    return "It asks you before anything is sent, paid or published." if w.get("asks_first") else "Nothing is sent, paid or published for you."


def path(r, w, on, root=""):
    """One job from start to finish."""
    step = lambda mark, title, text, right, last="": (f'<li class="st{last}">{use(mark, "mark")}<div><h3>{title}</h3><p class="q">{text}</p></div><div class="right">{right}</div></li>')
    asks = "".join(f'<p class="bubble">{E(q)}</p>' for _, q in w["questions"])
    work = '<ol class="work">' + "".join(f'<li>{use("tick", "tick")}{E(t)}</li>' for _, t in w["work"]) + "</ol>"
    checks = f'<div class="sealed">{use("seal", "seal")}<ul>' + "".join(f"<li>{E(q)}</li>" for _, q in w["checks"]) + "</ul></div>"
    gets = '<ul class="gets">' + "".join(f'<li>{use("g-" + p, "get")}<span>{E(t)}</span></li>' for _, p, t in w["gets"]) + "</ul>"
    nxt = ""
    if w["next"]:
        s, name, why = w["next"]
        nxt = f'<div class="nextjob"><p class="lab">A good next job</p><p class="nm"><a href="{root}autopilots/{s}/">{E(name)}</a></p><p class="q">{E(why)}</p></div>'
    go = f'<a class="gbtn" href="#start" data-start>Start this job</a>'
    return (f'<div class="jobpath{" on" if on else ""}" data-for="{r["slug"]}"><div class="lead-in"><h2>{E(w["card"])}, from start to finish</h2>'
            f'<p class="big">It takes about {E(minutes(r["time_estimate"]))}. Here is the whole path.</p></div><ol class="line">'
            + step("dot", "You answer a few questions", "It asks one at a time, so it works from your facts. Not sure? Type “skip”.", asks)
            + step("dot", "Your AI does the work", "It follows our steps in order. To carry on later, open the same chat again.", work)
            + step("dot", "It checks what it made", "It goes through a list before it says the job is done, and fixes what fails.", checks)
            + step("dot", "You get something you can use", "Read it, change it, make it yours.", gets)
            + step("dia", "You decide what happens next", leaves(w), nxt + go, " last")
            + "</ol></div>")


def three_steps(slug, name, first, paste, on, link=""):
    """Copy, paste, send. The words stay readable, and can be selected by hand without JavaScript."""
    li = lambda n, t, body: f'<li>{use("dot", "mark")}<h3>{n}. {t}</h3>{body}</li>'
    return (f'<div class="jobgo{" on" if on else ""}" data-for="{slug}"><ol class="three">'
            + li(1, "Copy the words", f'<p class="q">For: <span class="jn">{E(name)}</span>.{link}</p><p><button type="button" class="gbtn" data-paste="w-{slug}">Copy the words</button></p>'
                 f'<details class="words"><summary>See the words</summary><textarea id="w-{slug}" readonly rows="9" aria-label="The words to paste">{E(paste)}</textarea></details>')
            + li(2, "Paste them in your AI", '<p class="q">Open ChatGPT, Claude or Gemini and paste them in the message box. No account yet? A free one is enough to try.</p>')
            + li(3, "Press send", f'<p class="q">It asks its first question straight away:</p><p class="bubble first"><span class="ui">{E(first)}</span></p>')
            + "</ol></div>")


def which_ai(root="", slug="any", upload=True):
    """Which AI: a link, a way to keep the job, and help. On a job page the download is that job's own file."""
    ps = SP.platforms(); job = {"slug": slug, "button": "", "sentence": ""}
    ais = "".join(f'<button type="button" class="pick" data-ai="{k}" data-pid="{pid}" aria-pressed="false">{E(n)}</button>' for k, n, pid in AIS)
    keeps = "".join(SP.keep_block(p, job, upload) for i, p in ps.items() if i != "none").replace('href="downloads/', f'href="{root}downloads/')
    return (f'<div class="which"><h3>Which AI do you use?</h3><p class="q">Choose it for a link, a way to keep this job for next time, and help if you get stuck.</p><div class="picks">{ais}</div>'
            '<div id="kind" hidden><p>Is your ChatGPT account personal or for work?</p><div class="picks"><button type="button" class="pick" data-pid="chatgpt-personal" aria-pressed="false">Personal</button>'
            '<button type="button" class="pick" data-pid="chatgpt-work" aria-pressed="false">Work</button></div></div>'
            f'<p class="openit" hidden><a target="_blank" rel="noopener" href="#">Open it in a new tab</a></p>{keeps}</div>')


def gate_ask(step, stage):
    """The question a goal stops on, in plain words."""
    ask = stage["gate"]["ask"]
    if step.get("ask"): return step["ask"]
    return "Are you done, or should something change?" if ask.startswith("Are you done") else "Carry on, change something, or skip the next step?"


def goal_line(f, g, root="", who=""):
    """A bigger goal as joined cards. The diamond stands only where the goal really stops and asks."""
    stages = {s["id"]: s for s in f["stages"]}
    assert [s["id"] for s in g["steps"]] == list(stages), f"{f['slug']}: the wording does not follow the goal's own steps"
    lis = ""
    for i, st in enumerate(g["steps"]):
        gate = bool(stages[st["id"]].get("gate")); last = i == len(g["steps"]) - 1
        mark = f'{use("dia", "mark")}<span class="vh">Then you decide.</span>' if gate else ""
        lis += (f'<li class="{"asks " if gate else ""}{"last" if last else ""}"><span class="mini-card">{use("frame-s", "fs")}<strong>{E(st["name"])}</strong>{use("p-" + st["pic"], "pic")}</span>{mark}</li>')
    return (f'<div class="goal"{who}><h3><a href="{root}workflows/{f["slug"]}/">{E(g["title"])}</a></h3><p class="q">{E(g["line"])} {E(minutes(f["duration"]))}.</p>'
            f'<div class="scroller" tabindex="0" role="group" aria-label="The steps of: {E(g["title"])}"><ol class="cards">{lis}</ol></div></div>')


def takes(r):
    t = minutes(r["time_estimate"])
    return ("about " if t[:1].isdigit() else "") + t


def job_box(r, w, area, words_of, root="", level="h2", more=True):
    """One job: what you get, how it starts, and three things to do. The same box on the home page and on the job's own page."""
    s = r["slug"]; gets = "".join(f"<li>{E(t)}</li>" for _, _, t in w["gets"]); nx = w["next"]
    nxt = f'<p class="nextjob"{"" if nx else " hidden"}>A good next job: <a href="{root}autopilots/{nx[0] if nx else s}/" data-job="{nx[0] if nx else s}">{E(words_of[nx[0]]["card"]) if nx else ""}</a></p>'
    link = f'<p class="more"><a href="{root}autopilots/{s}/">More about this job</a></p>' if more else ""
    opens = "".join(f'<a href="{u}" target="_blank" rel="noopener">Open {n}</a>' for n, u in OPEN)
    return (f'<div class="job" id="job" tabindex="-1" role="group" aria-label="The job you chose"><div><p class="area">{E(area)}</p><{level}>{E(w["card"])}</{level}><p class="t">You get</p><ul>{gets}</ul>'
            f'<p class="quiet">Takes <span id="takes">{E(takes(r))}</span>. It starts by asking:</p><p class="asks ui">{E(first_question(r))}</p>{nxt}{link}</div>'
            f'<div class="go"><h3>Start it now</h3><ol><li><div><button type="button" class="b js-only" id="copy">Copy the words</button><p class="quiet">They hold every step, so you write nothing.</p>'
            f'<p class="nojs"><a href="{root}downloads/simple/{s}.txt">Open the words, then copy them</a></p></div></li>'
            f'<li><div><p>Paste them in the AI you already use.</p>{opens}</div></li><li><div><p>Answer its questions. It does the work, checks it, and shows you.</p></div></li></ol></div></div>')


def job_list(grouped, words_of, root=""):
    """Every job once, by kind of work. Real links; on the home page a click fills the box."""
    first = grouped[0][0]["id"]
    tabs = "".join(f'<button type="button" class="pill" data-g="{g["id"]}" aria-pressed="{"true" if g["id"] == first else "false"}">{E(g["name"])}</button>' for g, _ in grouped)
    out = ""
    for g, js in grouped:
        lis = "".join(f'<li><a href="{root}autopilots/{r["slug"]}/" data-job="{r["slug"]}">{E(words_of[r["slug"]]["card"])}</a></li>' for r in sorted(js, key=lambda r: words_of[r["slug"]]["card"].lower()))
        out += f'<div class="grp{" on" if g["id"] == first else ""}" data-g="{g["id"]}"><h3>{E(g["name"])} <span>{len(js)}</span></h3><ul>{lis}</ul></div>'
    return f'<div class="tabs8" role="group" aria-label="Kinds of job">{tabs}</div><div class="cols">{out}</div>'


def goal_row(f, g, root="", rest=False, attr=""):
    """A bigger goal in one row. The diamond stands only where the goal really stops and asks."""
    stages = {x["id"]: x for x in f["stages"]}
    assert [x["id"] for x in g["steps"]] == list(stages), f"{f['slug']}: the wording does not follow the goal's own steps"
    lis = "".join(f'<li><span>{"<i class=d></i>" if stages[x["id"]].get("gate") else ""}{E(x["name"])}{"<span class=vh>, then you decide</span>" if stages[x["id"]].get("gate") else ""}</span></li>' for x in g["steps"]).replace("<i class=d>", '<i class="d">').replace("<span class=vh>", '<span class="vh">')
    return (f'<div class="goalrow{" rest" if rest else ""}"{attr}><div><h3><a href="{root}workflows/{f["slug"]}/">{E(g["title"])}</a> <span>{E(minutes(f["duration"]))}</span></h3><p class="quiet">{E(g["line"])}</p><ol class="steps">{lis}</ol></div>'
            f'<button type="button" class="b line js-only" data-goal="{f["slug"]}">Copy the words to start</button></div>')


LEGEND = '<p class="legend"><i class="d"></i> It stops here and you decide before it goes on.</p>'


def home_body(autopilots, flows, summary, grouped, search, goal_words):
    goals = J("site_src/simple.json")["goals"]; words = all_words(); have = {r["slug"]: r for r in autopilots}; fl = {f["slug"]: f for f in flows}
    n_jobs, n_goals = len(autopilots), len(flows); area = {r["slug"]: g for g, js in grouped for r in js}
    first = FIRST_JOB if FIRST_JOB in have else autopilots[0]["slug"]
    jobs = {s: [area[s]["id"], words[s]["card"], takes(r), [t for _, _, t in words[s]["gets"]], first_question(r), words[s]["next"][0] if words[s]["next"] else ""] for s, r in have.items()}
    blob = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("<", chr(92) + "u003c")
    data = blob({"first": first, "groups": {g["id"]: g["name"] for g, _ in grouped}, "jobs": jobs, "search": search})
    tries = "".join(f'<button type="button" class="pill" data-job="{s}">{E(t)}</button>' for t, s in TRY if s in have)
    row = lambda n, name, text, width, dim: f'<li><strong>{n:,}</strong><div><p class="n">{name}</p><p class="quiet">{text}</p><i aria-hidden="true" style="width:{width}%;opacity:{dim}"></i></div></li>'
    sums = (row(summary["skills"], "skills found and scored", f'From {summary["repos"]} public collections. Each one gets a score, by <a href="{REPO}/blob/main/METHODOLOGY.md">rules anyone can read</a>.', 100, .3)
            + row(summary["winners"], "kept", "Only the best one for each task stays. This is checked again every day.", 42, .5)
            + row(n_jobs, "ready jobs", "We join the best ones, in the right order, so a whole job gets finished.", 20, .75)
            + row(n_goals, "bigger goals", "Jobs joined end to end, such as taking an idea all the way to launch.", 8, 1))
    fact = lambda t, x: f"<div><h3>{t}</h3><p>{x}</p></div>"
    facts = (fact("It asks before it starts", "One simple question at a time, so the work is built on your facts.")
             + fact("It checks its own work", "Before it says the job is done, it checks the result against a list and fixes what fails.")
             + fact("You stay in charge", "It never sends, pays or publishes anything without your yes. You read it first.")
             + fact("It works where you already are", "ChatGPT, Claude, Gemini and others. Nothing to install to try it."))
    order = [s for s in HOME_GOALS if s in fl] + [f["slug"] for f in flows if f["slug"] not in HOME_GOALS]; shown = len([s for s in HOME_GOALS if s in fl])
    rows = "".join(goal_row(fl[s], goals[s], rest=i >= shown) for i, s in enumerate(order))
    return (f'<script type="application/json" id="data">{data}</script><script type="text/plain" id="goalwords">{goal_words("{goal}")}</script>'
        '<section class="need"><p class="free">Free. Updated every day.</p><h1>Say what you need done. Your AI gets the best way to do it.</h1>'
        f'<p class="sub">People around the world share instructions that make AI good at one task. We score {summary["skills"]:,} of them every day, keep the best, and join them into {n_jobs} ready jobs.</p>'
        '<form id="find" class="js-only" role="search"><label for="need">What do you need done?</label><div class="field"><input id="need" type="text" autocomplete="off" placeholder="For example: chase an unpaid invoice"><button type="submit" class="b">Find</button></div>'
        f'<ul id="hits"></ul><p id="said" role="status"></p><p class="vh" id="count" role="status"></p><div class="try"><span>Try:</span>{tries}</div></form></section>'
        f'<section class="boxed">{job_box(have[first], words[first], area[first]["name"], words)}<p class="vh" id="now" role="status"></p></section>'
        f'<section id="how"><div class="in"><h2>How skillworld works</h2><p class="sub">A skill is a set of instructions that teaches AI one task. There are thousands, and nobody has time to try them all. So we do it for you.</p><ol class="sums">{sums}</ol>'
        f'<div class="facts">{facts}</div><p><a href="watch/">Watch a job being done</a></p></div></section>'
        f'<section id="jobs" class="white"><div class="in"><h2>All {n_jobs} jobs</h2><p class="sub">Tap any job to see what you get and start it.</p>{job_list(grouped, words)}</div></section>'
        f'<section id="goals"><div class="in"><h2>{n_goals} bigger goals</h2><p class="sub">When one job isn’t enough, these join several in the right order. Each step hands its result to the next.</p>{LEGEND}'
        '<p class="company quiet">Running a company? There is a whole line of jobs for <a href="companies/">a startup, an agency or an online shop</a>.</p>'
        f'{rows}<p class="allgoals js-only"><button type="button" class="b line" id="moregoals" aria-expanded="false" data-all="Show all {n_goals} bigger goals">Show all {n_goals} bigger goals</button></p></div></section>'
        f'<section id="file" class="onefile-band"><div class="in"><div><h2>Use it often? Keep all {n_jobs} jobs in one file.</h2><p>Add one file to your AI, once. After that you just say what you need, and it picks the right job by itself.</p></div><a class="b" href="get/">Get the one file</a></div></section>')


def without_story(page):
    """The home page without the one section that explains what a skill is. Everywhere else visitors never read that word."""
    a = page.index('<section id="how">'); b = page.index("</section>", a)
    return page[:a] + page[b:]
