"""The other ruby and gold pages (build-new-website.md): All jobs, one page per job, Bigger goals, one page per goal.

build_site.py calls these. Wording is in site_src/simple.json, the eight groups in site_src/world.json, the map in site_src/map.svg.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "scout", "scripts"))
import find as SCOUT  # noqa: E402
import home_page as HP  # noqa: E402
import simple_pages as SP  # noqa: E402
E, J, use = HP.E, HP.J, HP.use
RAW = "https://raw.githubusercontent.com/Hitendra1632/skillworld/main/jobs/"
WHO = {"founder": "Starting a business", "developer": "Building software", "marketer": "Marketing", "freelancer": "Freelancing", "student": "Studying", "analyst": "Working with numbers",
       "jobseeker": "Looking for work", "creator": "Making content", "everyday": "Everyday life"}
NUMBER = "zero one two three four five six seven eight nine ten".split()
ARROW = '<svg class="arrow" viewBox="0 0 26 10" aria-hidden="true"><path d="M0 5h22M18 1l5 4-5 4"/></svg>'


def words():
    return J("site_src/simple.json")["words"]


def groups(autopilots):
    """[(group, its jobs)]. Stops the build when a category has no group, or two."""
    gs = J("site_src/world.json")["groups"]; where = {}
    for g in gs:
        for c in g["categories"]:
            assert c not in where, f"category {c} is in two groups"
            where[c] = g["id"]
    lost = sorted({r["category"] for r in autopilots} - set(where))
    assert not lost, f"no group on the All jobs page for: {lost} (add them to site_src/world.json)"
    return [(g, [r for r in autopilots if where[r["category"]] == g["id"]]) for g in gs]


def search_data(autopilots):
    """What the search needs: Skill Scout's own word rules, and for each job the words Scout matches plus our plain ones."""
    index = {e["slug"]: e for e in J("scout/index/scout-index.json")["entries"] if e["kind"] == "autopilot"}
    w = words(); docs = []
    for g, js in groups(autopilots):
        for r in js:
            e = index.get(r["slug"], {"triggers": [r["title"]], "one_liner": r["one_liner"]}); x = w[r["slug"]]
            text = " ".join(e["triggers"]) + " " + e["one_liner"] + " " + " ".join([x["card"]] + [t for _, t in x["work"]] + [t for _, _, t in x["gets"]])
            count = {}
            for t in SCOUT.toks(text): t = SCOUT.stem(t); count[t] = count.get(t, 0) + 1
            docs.append([r["slug"], g["id"], sorted({SCOUT.stem(t) for t in SCOUT.toks(r["slug"].replace("-", " ") + " " + x["card"])}), count])
    return {"stop": sorted(SCOUT.STOP), "syn": SCOUT.SYN, "docs": docs}


def as_json(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("<", chr(92) + "u003c")


def all_jobs_body(autopilots, root="../"):
    w = words(); gs = groups(autopilots); n = len(autopilots)
    assert sum(len(js) for _, js in gs) == n
    svg = open(os.path.join(ROOT, "site_src", "map.svg"), encoding="utf-8").read().strip()
    first = gs[-1][0]["id"]
    tags = "".join(f'<button type="button" class="tag-btn" data-group="{g["id"]}" aria-pressed="{"true" if g["id"] == first else "false"}" style="left:{g["x"]}%;top:{g["y"]}%"><span>{E(g["name"])}</span> <span class="c">{len(js)}</span></button>' for g, js in gs)
    pills = "".join(f'<button type="button" class="pick" data-group="{g["id"]}" aria-pressed="{"true" if g["id"] == first else "false"}">{E(g["name"])} {len(js)}</button>' for g, js in gs)
    secs = ""
    for g, js in gs:
        lis = ""
        for r in sorted(js, key=lambda r: not r.get("featured")):
            x = w[r["slug"]]
            then = f'<span class="then">{ARROW}then {E(x["next"][1])}</span>' if x["next"] else ""
            lis += f'<li data-slug="{r["slug"]}"><a href="{root}autopilots/{r["slug"]}/"><span class="jt">{E(x["card"])}</span><span class="q">{E(x["gets"][0][2])}, {E(x["gets"][1][2][0].lower() + x["gets"][1][2][1:])}</span>{then}</a></li>'
        secs += f'<div class="group{" on" if g["id"] == first else ""}" data-group="{g["id"]}" id="g-{g["id"]}"><h2 tabindex="-1">{E(g["name"])}</h2><p class="big">{E(g["what"])}.</p><ul class="joblist">{lis}</ul></div>'
    svg = svg.replace(f'class="place" data-place="{first}"', f'class="place on" data-place="{first}"')
    return (f'<script type="application/json" id="search">{as_json(search_data(autopilots))}</script>'
            f'<section class="top wide-top"><div class="split"><div><h1>Find the job you want done</h1><p>{n} jobs, grouped by what you need. Tap a place, or search.</p></div>'
            '<form id="ask" role="search"><label for="goal">Say it in your own words</label><div class="row2"><input id="goal" type="search" autocomplete="off" placeholder="For example: chase my invoices"><button class="gbtn" type="submit">Find</button></div><p id="said" role="status"></p></form></div>'
            f'<div class="pillrow" role="group" aria-label="Groups of jobs">{pills}</div>'
            f'<div class="mapwrap" id="mapwrap"><div class="mapbox">{svg}<div role="group" aria-label="Places on the map">{tags}</div></div></div></section>'
            f'<section id="list"><div class="in"><div id="hits" hidden><h2 tabindex="-1">These fit best</h2><ul class="joblist"></ul></div>{secs}</div></section>')


def job_top(rc, job, root):
    """A job's own page: the card, the whole path, how to start, then an example."""
    x = words()[rc["slug"]]
    bad = HP.problems(rc["slug"], x, rc)
    assert not bad, "the wording no longer matches: " + "; ".join(bad)
    paste = open(os.path.join(ROOT, "dist", "portable", rc["slug"], "paste.txt"), encoding="utf-8").read()
    upload = os.path.exists(os.path.join(ROOT, "dist", "portable", rc["slug"], rc["slug"] + ".zip"))
    gets = ", ".join(t[0].lower() + t[1:] if not t.startswith(("AI ", "PDF")) else t for _, _, t in x["gets"])
    card = (f'<div class="card chosen" aria-hidden="true"><svg class="fr"><use href="#frame"/></svg><strong>{E(x["card"])}</strong><svg class="pic"><use href="#p-{x["pic"]}"/></svg></div>')
    code = f'<p class="q">{SP.CODE_NOTE}</p>' if rc["audience"] == "developer" else ""
    steps = "".join(f'<li>{use("dia" if s["checkpoint"] else "dot", "mark")}<span><span class="ui">{E(s["plain"])}</span>{"<small>Then it stops and asks you.</small>" if s["checkpoint"] else ""}</span></li>' for s in rc["steps"])
    return (HP.sprite()
            + f'<section class="top job-top"><div class="split"><div><h1>{E(x["card"])}</h1><p>You get: {E(gets)}.</p>{code}<p class="cta-line"><a class="gbtn" href="#start" data-start>Start this job</a></p></div>{card}</div></section>'
            + f'<section id="see"><div class="in">{HP.path(rc, x, True, root)}</div></section>'
            + '<section id="start" class="band"><div class="in"><h2 tabindex="-1">Start it in the AI you already use</h2><p class="big">These words carry all the steps, so you don’t have to write them.</p>'
            + HP.three_steps(rc["slug"], x["card"], HP.first_question(rc), paste, True) + HP.which_ai(root, rc["slug"], upload) + "</div></section>"
            + f'<section id="example"><div class="in simple2">{SP.job_example(rc, job, root)}<details class="every"><summary>See every step</summary><ol class="steplist">{steps}</ol></details></div></section>')


def goals_body(flows, root="../"):
    gl = J("site_src/simple.json")["goals"]
    whos = [k for k in WHO if any(f["audience"] == k for f in flows)]
    lost = sorted({f["audience"] for f in flows} - set(WHO))
    assert not lost, f"no name for who a goal is for: {lost}"
    picks = '<button type="button" class="pick" data-who="" aria-pressed="true">Everyone</button>' + "".join(f'<button type="button" class="pick" data-who="{k}" aria-pressed="false">{E(WHO[k])}</button>' for k in whos)
    first = HP.HOME_GOALS + [f["slug"] for f in flows if f["slug"] not in HP.HOME_GOALS]
    by = {f["slug"]: f for f in flows}
    lines = "".join(HP.goal_line(by[s], gl[s], root, f' data-for-who="{by[s]["audience"]}"') for s in first if s in by)
    return (HP.sprite() + '<section class="top wide-top"><div class="split"><h1>When one job isn’t enough</h1>'
            '<p>Bigger goals are jobs joined in the right order. Each one hands its result to the next.</p></div>'
            f'<div class="pillrow always" role="group" aria-label="Who it is for">{picks}</div><p class="vh" id="shown" aria-live="polite"></p></section>'
            f'<section id="goals"><div class="in"><p class="key">{use("dia", "mark")}<span>This mark means you decide before it goes on.</span></p>{lines}</div></section>')


def goal_words(slug):
    """What people paste. It works in any AI that can open links, and says so when it cannot."""
    return (f"Open {RAW}{slug}.md and follow it, one step at a time. If you cannot open that link, say so and do not guess.\n"
            "What I want: [say it here]\n")


def goal_top(f, root):
    g = J("site_src/simple.json")["goals"][f["slug"]]; st = {s["id"]: s for s in f["stages"]}
    assert [s["id"] for s in g["steps"]] == list(st), f"{f['slug']}: the wording does not follow the goal's own steps"
    n = len(g["steps"]); lis = ""; w = words()
    for i, s in enumerate(g["steps"], 1):
        stage = st[s["id"]]; gate = stage.get("gate"); last = i == n
        jobs = [r["autopilot"] for r in stage["run"] if r.get("autopilot") in w]
        ask = f'<p class="decide"><b>You decide:</b> {E(HP.gate_ask(s, stage))}</p>' if gate else ""
        hands = f'<p class="hands"><b>Hands on</b> {E(s["hands"])}</p>' if s["hands"] else ""
        rep = {"weekly": "every week", "monthly": "every month", "daily": "every day"}.get(stage.get("repeat"))
        again = f'<p class="hands">This one repeats {rep}, for as long as you want.</p>' if rep else ""
        links = f'<p class="q">Only need this part? <a href="{root}autopilots/{jobs[0]}/">{E(w[jobs[0]]["card"])}</a></p>' if jobs else ""
        lis += (f'<li class="jr{" last" if last else ""}"><span class="mini-card">{use("frame-s", "fs")}<strong>{E(s["name"])}</strong>{use("p-" + s["pic"], "pic")}</span>{use("dia" if gate else "dot", "mark")}'
                f'<div><h2>{i}. {E(s["name"])}</h2><p class="what">{E(s["what"])}</p>{ask}{hands}{again}{links}</div></li>')
    count = NUMBER[n].capitalize() if n < len(NUMBER) else str(n)
    say = goal_words(f["slug"])
    warn = '<p class="q">Some parts are legal or money drafts. Have a professional check them.</p>' if f.get("sensitive") else ""
    return (HP.sprite() + f'<section class="top wide-top"><div class="split"><h1>{E(g["heading"])}</h1><div><p>{count} steps, joined in the right order. Each one hands its result to the next. It takes {E(HP.minutes(f["duration"]))}.</p>{warn}'
            '<p class="cta-line"><button type="button" class="gbtn" data-paste="w-goal">Copy the words to start</button></p>'
            f'<details class="words"><summary>See the words</summary><textarea id="w-goal" readonly rows="4" aria-label="The words to paste">{E(say)}</textarea></details></div></div></section>'
            f'<section id="steps"><div class="in narrow"><ol class="jsteps">{lis}</ol></div></section>'
            '<section class="band"><div class="in ends"><div><h2>Stop today, carry on tomorrow</h2><p class="big">Open the same chat again and say “carry on”. If the chat is gone, tell a new one which step you reached and paste what you have so far.</p>'
            '<p class="big">Your AI has to be able to open links. If it can’t, start with one job instead: copying those words is all it needs.</p></div>'
            f'<a class="gbtn" href="{root}jobs/">Choose one job instead</a></div></section>')
