"""The home page (build-new-website.md): say what you need, see the job, copy the words. Then the story and everything skillworld can do.

build_site.py calls home_body(). Wording is in site_src/simple.json ("words" and "goals"); every number comes from data/.
The rows and the job box are used again by plain_pages.py.
"""
import html, json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_portable as BP  # noqa: E402
import simple_pages as SP  # noqa: E402
E = html.escape
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

FIRST_JOB = "launch-a-product"
TRY = [("Launch my product", "launch-a-product"), ("Find a job", "find-a-job"), ("Get paid", "chase-unpaid-invoices"), ("Plan my week", "plan-my-week"), ("Fix a bug", "bug-to-fix-with-tests"), ("Make a brand kit", "brand-kit")]
HOME_GOALS = ["land-a-new-job", "launch-and-sell-end-to-end", "run-an-online-shop"]
REPO = "https://github.com/Hitendra1632/skillworld"
OPEN = [("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/new"), ("Gemini", "https://gemini.google.com/app")]
AIS = [("claude", "Claude", "claude"), ("chatgpt", "ChatGPT", ""), ("gemini", "Gemini", "gemini"), ("other", "Another AI", "other")]

minutes = lambda t: re.sub(r"\bmin\b", "minutes", t).replace("then a weekly loop", "then a little each week")


def next_job(r, have=None):
    """The job's first "next", or None. have = the jobs that were built today: a next job can be missing on a day one of its parts left."""
    n = (r.get("next") or [None])[0]
    return n if n and (have is None or n["autopilot"] in have) else None


def problems(slug, w, r, have=None):
    """Where the plain wording no longer matches the job's own file."""
    out = []
    if [q[0] for q in w["questions"]] != [i["name"] for i in r["inputs"][:3]]: out.append("questions are not the job's first three")
    order = [s["id"] for s in r["steps"]]; used = [s for ids, _ in w["work"] for s in ids]
    if [s for s in used if s not in order]: out.append("work names a step the job does not have")
    firsts = [order.index(ids[0]) for ids, _ in w["work"] if ids[0] in order]
    if firsts != sorted(firsts): out.append("work is not in the job's order")
    if [c for c, _ in w["checks"] if c not in {d["id"] for d in r["done_when"]}] or len(w["checks"]) != 3: out.append("checks do not match")
    if [f for f, _, _ in w["gets"] if f not in r["outputs"]]: out.append("gets names a file the job does not make")
    nxt = next_job(r, have)
    if bool(nxt) != bool(w["next"]) or (nxt and nxt["autopilot"] != w["next"][0]): out.append("the next job does not match")
    return [f"{slug}: {p}" for p in out]


PLAIN = {"autopilot": "job", "workflow": "plan", "orchestration": "plan", "agent": "helper", "llm": "AI", "model": "AI", "prompt": "message", "verifier": "check", "skill": "guide", "judge": "check", "plugin": "add-on",
         "zip": "file", "powershell": "command line", "start line": "first message", "slash command": "command", "run": "do", "repo": "project", "repository": "project", "catalogue": "list", "terminal": "command line"}


def tame(t):
    """The job's own words, with engineer words swapped for plain ones."""
    def swap(m):
        w = m.group(0).lower().replace("plug-in", "plugin"); one = w if w in PLAIN else w[:-1]
        new = PLAIN.get(one, "job") + ("s" if w != one and one not in ("run", "llm") else "")
        return new.capitalize() if m.group(0)[0].isupper() else new
    for rx in (SP.BANNED, SP.BANNED_NEW): t = rx.sub(swap, t)
    return t


def fallback(r, have=None):
    """Wording taken from the job's own file, for a new job nobody has worded yet or one that changed. True, only less polished."""
    one = lambda t: tame(re.split(r"(?<=[.?!]) ", BP.neutral(t).strip())[0])
    steps = r["steps"]; pick = steps if len(steps) <= 5 else [steps[round(i * (len(steps) - 1) / 4)] for i in range(5)]
    name = lambda f: tame(f.strip("/").rsplit(".", 1)[0].replace("-", " ").replace("_", " ").capitalize())
    titles = {x["slug"]: x["title"] for x in J("data/autopilots.json")}; nxt = next_job(r, titles if have is None else have); done = J("site_src/simple.json")["words"]
    return dict(card=tame(r["title"]), pic="ticks", ask="Help me with this", questions=[[i["name"], one(i["ask"])] for i in r["inputs"][:3]], work=[[[s["id"]], tame(s["plain"])] for s in pick],
                checks=[[c["id"], one(c["check"])] for c in r["done_when"][:3]], gets=[[f, "sheet" if f.endswith((".csv", ".xlsx")) else "doc", name(f)] for f in r["outputs"][:4]],
                next=[nxt["autopilot"], done.get(nxt["autopilot"], {}).get("card") or tame(titles[nxt["autopilot"]]), one(nxt["why"])] if nxt else None, asks_first=True, unworded=True)


_WORDS = {}


def all_words(jobs=None):
    """{slug: wording}. Hand-written wording is used only while it still matches the job's file. A next job that was not built today is left out."""
    if jobs is None and _WORDS: return _WORDS
    built = J("data/autopilots.json"); mine = J("site_src/simple.json")["words"]; out = {}
    have = {r["slug"] for r in (built if jobs is None else built + list(jobs))}
    for r in built if jobs is None else jobs:
        s = r["slug"]; w = mine[s] if s in mine and not problems(s, mine[s], r) else fallback(r, have)
        out[s] = dict(w, next=None) if w["next"] and w["next"][0] not in have else w
    if jobs is None: _WORDS.update(out)
    return out


def first_question(r):
    return BP.neutral(r["inputs"][0]["ask"])


def leaves(w):
    """What we can promise at the end. A few jobs can publish or build something, but only after a yes."""
    return "It asks you before anything is sent, paid or published." if w.get("asks_first") else "Nothing is sent, paid or published for you."


def start_to_end(r, w, root=""):
    """One job in four plain parts: what it asks, does, checks, and what you decide."""
    ul = lambda xs: "<ul>" + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul>"
    nxt = f'<p>A good next job: <a href="{root}autopilots/{w["next"][0]}/">{E(w["next"][1])}</a>. {E(w["next"][2])}</p>' if w["next"] else ""
    return ('<ol class="parts">'
            f'<li><div><h3>You answer a few questions</h3><p class="quiet">One at a time. Not sure? Type “skip”.</p>{ul(q for _, q in w["questions"])}</div></li>'
            f'<li><div><h3>Your AI does the work</h3><p class="quiet">It follows our steps in order. To carry on later, open the same chat again.</p>{ul(t for _, t in w["work"])}</div></li>'
            f'<li><div><h3>It checks what it made</h3><p class="quiet">Before it says the job is done, it goes through a list and fixes what fails.</p>{ul(c for _, c in w["checks"])}</div></li>'
            f'<li><div><h3>You decide what happens next</h3><p class="quiet">{leaves(w)}</p>{nxt}</div></li></ol>')


def which_ai(root="", slug="any", upload=True):
    """Which AI: a way to keep the job for next time, and help. The download is that job's own file."""
    ps = SP.platforms(); job = {"slug": slug, "button": "", "sentence": ""}
    ais = "".join(f'<button type="button" class="pill pick" data-ai="{k}" data-pid="{pid}" aria-pressed="false">{E(n)}</button>' for k, n, pid in AIS)
    keeps = "".join(SP.keep_block(p, job, upload) for i, p in ps.items() if i != "none").replace('href="downloads/', f'href="{root}downloads/')
    return (f'<div class="which js-only"><h2>Use this job often?</h2><p class="sub">Which AI do you use? Choose it to keep this job for next time, or to get help if you are stuck.</p><div class="picks">{ais}</div>'
            '<div id="kind" hidden><p>Is your ChatGPT account personal or for work?</p><div class="picks"><button type="button" class="pill pick" data-pid="chatgpt-personal" aria-pressed="false">Personal</button>'
            f'<button type="button" class="pill pick" data-pid="chatgpt-work" aria-pressed="false">Work</button></div></div>{keeps}</div>')


def gate_ask(step, stage):
    """The question a goal stops on, in plain words."""
    ask = stage["gate"]["ask"]
    if step.get("ask"): return step["ask"]
    return "Are you done, or should something change?" if ask.startswith("Are you done") else "Carry on, change something, or skip the next step?"


def takes(r):
    t = minutes(r["time_estimate"])
    return ("about " if t[:1].isdigit() else "") + t


_BY = {}


def by():
    """{skill: who made it}, from the skills that were kept."""
    if not _BY: _BY.update({s["name"]: s["repo"].split("/")[0] for s in J("data/skills.json") if s["status"] == "winner"})
    return _BY


def pieces(r, w):
    """The job as pieces: [what this part does, [[skill, its author], ...]]. Every skill the job really uses is shown, in its real order.
    A step our wording does not name belongs to the part before it."""
    who = by(); part = {i: n for n, (ids, _) in enumerate(w["work"]) for i in ids}; has = [[] for _ in w["work"]]; n = 0
    for s in r["steps"]:
        n = part.get(s["id"], n); has[n].append(s["skill"])
    return [[text, [[k, who.get(k, "")] for k in dict.fromkeys(has[n])]] for n, (_, text) in enumerate(w["work"])]


def made_of(ps):
    n = len({s for _, ss in ps for s, _ in ss})
    return f"One autopilot, made of {n} skill{'' if n == 1 else 's'}"


def colours(ps):
    """One colour for one skill: a part done by the same skill as an earlier part has that part's colour."""
    seen = {}
    return [seen.setdefault(ss[0][0] if ss else "", len(seen)) % 5 for _, ss in ps]


def piece(n, text, skills):
    few = len(skills) < 3; each = [f'<b class="ui">{E(s.replace("-", " "))}</b>{f" by {E(a)}" if a and few else ""}' for s, a in skills]   # three or more: names only, or the piece becomes a wall of text
    names = " and ".join(each) if few else ", ".join(each[:-1]) + " and " + each[-1]
    return f'<li class="c{n}"><p>{E(text)}</p><small>Skill{"s" if len(skills) > 1 else ""}: {names}</small></li>'


def job_box(r, w, area, words_of, root="", level="h2", more=True, paste="", note=""):
    """One job: the skills that click together into its autopilot, what you get, and three things to do. The same box on the home page and on the job's own page."""
    s = r["slug"]; gets = "".join(f"<li>{E(t)}</li>" for _, _, t in w["gets"]); nx = w["next"]; ps = pieces(r, w)
    nxt = f'<p class="nextjob"{"" if nx else " hidden"}>A good next job: <a href="{root}autopilots/{nx[0] if nx else s}/" data-job="{nx[0] if nx else s}">{E(words_of[nx[0]]["card"]) if nx else ""}</a></p>'
    link = f'<p class="more"><a href="{root}autopilots/{s}/">More about this autopilot</a></p>' if more else ""
    see = f'<details class="words"><summary>See the words</summary><textarea id="w-{s}" readonly rows="9" aria-label="The words to paste">{E(paste)}</textarea></details>' if paste else ""
    opens = "".join(f'<a href="{u}" target="_blank" rel="noopener">Open {n}</a>' for n, u in OPEN)
    return (f'<div class="job" id="job" tabindex="-1" role="group" aria-label="{"This autopilot" if paste else "The autopilot you chose"}"><div class="head"><p class="area">{E(area)}</p><{level}>{E(w["card"])}</{level}><p class="made">{made_of(ps)}</p></div>'
            f'<ol class="pieces">{"".join(piece(n, *p) for n, p in zip(colours(ps), ps))}</ol>'
            f'<div class="out"><div class="gets">{note}<p class="t">What you get at the end</p><ul>{gets}</ul>'
            f'<p class="quiet">Takes <span id="takes">{E(takes(r))}</span>. It starts by asking:</p><p class="asks"><span class="ui">{E(first_question(r))}</span></p>{nxt}{link}</div>'
            f'<div class="go"><p class="t">Start it now</p><ol><li><div><button type="button" class="b js-only" id="copy"{f' data-paste="w-{s}"' if paste else ""}>Copy the words</button><p class="quiet">They hold every step, so you write nothing.</p>{see}'
            f'<p class="nojs"><a href="{root}downloads/simple/{s}.txt">Open the words, then copy them</a></p></div></li>'
            f'<li><div><p>Paste them in the AI you already use.</p>{opens}</div></li><li><div><p>Answer its questions. It does the work, checks it, and shows you.</p></div></li></ol></div></div></div>')


def job_list(grouped, words_of, root=""):
    """Every job once, by kind of work. Real links; on the home page a click fills the box."""
    first = grouped[0][0]["id"]
    tabs = "".join(f'<button type="button" class="pill" data-g="{g["id"]}" aria-pressed="{"true" if g["id"] == first else "false"}">{E(g["name"])}</button>' for g, _ in grouped)
    out = ""
    for g, js in grouped:
        lis = "".join(f'<li><a href="{root}autopilots/{r["slug"]}/" data-job="{r["slug"]}">{E(words_of[r["slug"]]["card"])}</a></li>' for r in sorted(js, key=lambda r: words_of[r["slug"]]["card"].lower()))
        out += f'<div class="grp{" on" if g["id"] == first else ""}" data-g="{g["id"]}" id="g-{g["id"]}"><h3>{E(g["name"])} <span>{len(js)}</span></h3><ul>{lis}</ul></div>'
    return f'<div class="tabs8" role="group" aria-label="Kinds of job">{tabs}</div><div class="cols">{out}</div>'


def goal_row(f, g, root="", rest=False, attr="", level="h3", title=""):
    """A bigger goal in one row. The diamond stands only where the goal really stops and asks."""
    stages = {x["id"]: x for x in f["stages"]}
    assert [x["id"] for x in g["steps"]] == list(stages), f"{f['slug']}: the wording does not follow the goal's own steps"
    lis = "".join(f'<li><span>{"<i class=d></i>" if stages[x["id"]].get("gate") else ""}{E(x["name"])}{"<span class=vh>, then you decide</span>" if stages[x["id"]].get("gate") else ""}</span></li>' for x in g["steps"]).replace("<i class=d>", '<i class="d">').replace("<span class=vh>", '<span class="vh">')
    deps = f.get("departments")   # a company map: its departments, side by side, not 22 steps in a row
    if deps: lis = "".join(f'<li><span>{E(d["name"])} ({len(d["jobs"])})</span></li>' for d in deps)
    return (f'<div class="goalrow{" rest" if rest else ""}"{attr}><div><{level}><a href="{root}workflows/{f["slug"]}/">{E(title or g["title"])}</a> <span>{E(minutes(f["duration"]))}</span></{level}><p class="quiet">{E(g["line"])}</p><ol class="steps{" dept" if deps else ""}">{lis}</ol></div>'
            f'<button type="button" class="b line js-only" data-goal="{f["slug"]}">Copy the words to start</button></div>')


LEGEND = '<p class="legend"><i class="d"></i> It stops here and you decide before it goes on.</p>'


def plan_pieces(f, g):
    """A whole plan's parts, clicked together. A company map shows its departments."""
    deps = f.get("departments"); names = [f'{d["name"]} ({len(d["jobs"])})' for d in deps] if deps else [s["name"] for s in g["steps"]]
    return f'<ol class="pieces solid" aria-label="The parts of this plan, in order">{"".join(f"<li><p>{E(n)}</p></li>" for n in names)}</ol>'


def plan_row(f, g, root=""):
    return f'<div class="plan"><h3><a href="{root}workflows/{f["slug"]}/">{E(g["title"])}</a></h3><p class="quiet">{E(g["line"])}</p>{plan_pieces(f, g)}</div>'


def home_body(autopilots, flows, summary, grouped, search, goal_words):
    goals = J("site_src/simple.json")["goals"]; words = all_words(); have = {r["slug"]: r for r in autopilots}; fl = {f["slug"]: f for f in flows}
    n_jobs, n_goals = len(autopilots), len(flows); area = {r["slug"]: g for g, js in grouped for r in js}
    first = FIRST_JOB if FIRST_JOB in have else autopilots[0]["slug"]
    jobs = {s: [area[s]["id"], words[s]["card"], takes(r), [t for _, _, t in words[s]["gets"]], first_question(r), words[s]["next"][0] if words[s]["next"] else "", pieces(r, words[s])] for s, r in have.items()}
    blob = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("<", chr(92) + "u003c")
    data = blob({"first": first, "groups": {g["id"]: g["name"] for g, _ in grouped}, "jobs": jobs, "search": search})
    tries = "".join(f'<button type="button" class="pill" data-job="{s}">{E(t)}</button>' for t, s in TRY if s in have)
    fact = lambda t, x: f"<div><h3>{t}</h3><p>{x}</p></div>"
    facts = (fact("It asks first", "One simple question at a time, so the work is built on your facts.")
             + fact("It checks its own work", "Before it says the job is done, it goes through a list and fixes what fails.")
             + fact("You say yes", "It never sends, pays or publishes anything without your yes."))
    plans = "".join(plan_row(fl[s], goals[s]) for s in HOME_GOALS if s in fl)
    kinds = "".join(f'<li><a href="jobs/#g-{g["id"]}">{E(g["name"])} <span>{len(js)}</span></a></li>' for g, js in grouped)
    return (f'<script type="application/json" id="data">{data}</script>'
        '<section class="need stage"><div class="in"><h1><span>One skill does one task.</span> <span>An autopilot finishes the job.</span></h1><div class="ask"><div>'
        '<p class="sub">Skills are instructions people share to make AI good at one thing. We find the best ones and click them together, so your AI does the work from start to finish.</p><p class="free">Free. Updated every day.</p></div>'
        '<form id="find" class="js-only" role="search"><label for="need">What do you need done?</label><div class="field"><input id="need" type="text" autocomplete="off" placeholder="For example: chase an unpaid invoice"><button type="submit" class="b">Find</button></div>'
        f'<ul id="hits"></ul><p id="said" role="status"></p><p class="vh" id="count" role="status"></p><div class="try" role="group" aria-label="Examples">{tries}</div></form></div>'
        f'{job_box(have[first], words[first], area[first]["name"], words)}<p class="vh" id="now" role="status"></p></div></section>'
        f'<section id="how"><div class="in"><h2>Bigger than one job? Autopilots click together too.</h2><p class="sub">That makes a whole plan. Each autopilot hands its result to the next, and it stops when there is something for you to decide.</p>{plans}'
        f'<p class="ctaline"><a class="b line" href="goals/">See all {n_goals} plans</a><a class="b line" href="companies/">Find the plan for your kind of company</a></p></div></section>'
        f'<section id="charge" class="soft"><div class="in"><h2>You stay in charge</h2><div class="facts">{facts}</div><p><a href="watch/">Watch an autopilot at work</a></p></div></section>'
        f'<section id="jobs"><div class="in"><h2>{n_jobs} autopilots, ready to use</h2><p class="sub">Every day we score {summary["skills"]:,} skills from {summary["repos"]} public collections, by <a href="{REPO}/blob/main/METHODOLOGY.md">rules anyone can read</a>, and keep the best {summary["winners"]}. These are made from them.</p>'
        f'<ul class="kinds">{kinds}</ul><p class="sub onefile">Use them often? <a href="get/">Put all {n_jobs} in your AI with one file</a>.</p></div></section>')
