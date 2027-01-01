"""The other pages (build-new-website.md): All jobs, one page per job, Bigger goals, one page per goal.

build_site.py calls these. Wording is in site_src/simple.json, the eight groups in site_src/world.json.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "scout", "scripts"))
import find as SCOUT  # noqa: E402
import home_page as HP  # noqa: E402
import simple_pages as SP  # noqa: E402
E, J = HP.E, HP.J
RAW = "https://raw.githubusercontent.com/Hitendra1632/skillworld/main/jobs/"
WHO = {"founder": "Starting a business", "developer": "Building software", "marketer": "Marketing", "freelancer": "Freelancing", "student": "Studying", "analyst": "Working with numbers",
       "jobseeker": "Looking for work", "creator": "Making content", "everyday": "Everyday life"}
RHYTHM = {"weekly": "every week", "monthly": "every month", "daily": "every day", "quarterly": "every three months"}
NUMBER = "zero one two three four five six seven eight nine ten".split()


DIA = '<i class="d"></i>'
GOALWORDS = lambda: f'<script type="text/plain" id="goalwords">{goal_words("{goal}")}</script>'


def words():
    return HP.all_words()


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
    w = words(); docs = []; mine = J("site_src/simple.json")["search"]
    for g, js in groups(autopilots):
        for r in js:
            e = index.get(r["slug"], {"triggers": [r["title"]], "one_liner": r["one_liner"]}); x = w[r["slug"]]
            text = " ".join(t for t in e["triggers"] if not t.startswith("run the ")) + " " + e["one_liner"] + " " + " ".join([x["card"]] + [t for _, t in x["work"]] + [t for _, _, t in x["gets"]])
            also = mine["also"].get(r["slug"], []); text += " " + " ".join(also)
            count = {}
            for t in SCOUT.toks(text): t = SCOUT.stem(t); count[t] = count.get(t, 0) + 1
            docs.append([r["slug"], g["id"], sorted({SCOUT.stem(t) for t in SCOUT.toks(r["slug"].replace("-", " ") + " " + x["card"] + " " + " ".join(also))}), count, [re.sub(r"[^a-z0-9]+", " ", p.lower().replace("’", "")).strip() for p in [x["card"]] + also]])
    return {"stop": sorted(SCOUT.STOP), "syn": SCOUT.SYN, "means": mine["means"], "docs": docs}


def as_json(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":")).replace("<", chr(92) + "u003c")


def all_jobs_body(autopilots, root="../"):
    gs = groups(autopilots); n = len(autopilots)
    assert sum(len(js) for _, js in gs) == n
    return (f'<section class="white"><div class="in"><h1 class="plainh1">All {n} autopilots</h1><p class="sub">Each one does a whole job from start to finish. Open one to see its skills, what you get and how to start. '
            f'<a href="{root}">Or say what you need</a>.</p>{HP.job_list(gs, words(), root)}</div></section>')


def job_top(rc, job, root):
    """A job's own page: the job box, an example, what happens from start to finish, then which AI and how to keep it."""
    x = words()[rc["slug"]]; g = next(g for g in J("site_src/world.json")["groups"] if rc["category"] in g["categories"])
    paste = open(os.path.join(ROOT, "dist", "portable", rc["slug"], "paste.txt"), encoding="utf-8").read()
    upload = os.path.exists(os.path.join(ROOT, "dist", "portable", rc["slug"], rc["slug"] + ".zip"))
    dev = rc["audience"] == "developer"; note = f'<p class="quiet need-note">{SP.CODE_NOTE}</p>' if dev else ""
    steps = "".join(f'<li{" class=" + chr(34) + "asks-you" + chr(34) if s["checkpoint"] else ""}><span class="ui">{E(s["plain"])}</span>{DIA + "<small>Then it stops and asks you.</small>" if s["checkpoint"] else ""}</li>' for s in rc["steps"])
    return (f'<section class="boxed stage"><div class="in"><p class="backto"><a href="{root}jobs/#g-{g["id"]}">All autopilots: {E(g["name"])}</a></p>{HP.job_box(rc, x, g["name"], words(), root, "h1", False, paste, note)}<p class="vh" id="now" role="status"></p></div></section>'
            f'<section id="example"><div class="in">{SP.job_example(rc, job, root)}</div></section>'
            f'<section id="whole" class="white"><div class="in"><h2>{E(x["card"])}, from start to finish</h2><p class="sub">It takes {E(HP.takes(rc))}.</p>{HP.start_to_end(rc, x, root)}'
            f'<details class="every"><summary>See every step</summary><ol class="steplist">{steps}</ol></details><p class="ctaline"><a class="b" href="#job">Start this job</a></p></div></section>'
            f'<section id="which"><div class="in">{SP.support_table(rc["slug"], dev, upload)}{HP.which_ai(root, rc["slug"], upload)}</div></section>')


def goals_body(flows, root="../"):
    gl = J("site_src/simple.json")["goals"]
    whos = [k for k in WHO if any(f["audience"] == k for f in flows)]
    lost = sorted({f["audience"] for f in flows} - set(WHO))
    assert not lost, f"no name for who a goal is for: {lost}"
    picks = '<button type="button" class="pill" data-who="" aria-pressed="true">Everyone</button>' + "".join(f'<button type="button" class="pill" data-who="{k}" aria-pressed="false">{E(WHO[k])}</button>' for k in whos)
    first = HP.HOME_GOALS + [f["slug"] for f in flows if f["slug"] not in HP.HOME_GOALS]
    by = {f["slug"]: f for f in flows}
    by_company = f'<p class="company quiet">Running a company? <a href="{root}companies/">See the plan for your kind of company</a>.</p>' if lines(flows) else ""
    rows = "".join(HP.goal_row(by[s], gl[s], root, attr=f' data-for-who="{by[s]["audience"]}"', level="h2") for s in first if s in by)
    return (GOALWORDS() + f'<section><div class="in"><h1 class="plainh1">{len(flows)} whole plans</h1><p class="sub">When one autopilot isn’t enough, a plan clicks several together. Each one hands its result to the next.</p>'
            f'<div class="tabs js-only" role="group" aria-label="Who it is for">{picks}</div><p class="vh" id="shown" role="status"></p>{HP.LEGEND}{by_company}{rows}</div></section>')


def goal_words(slug):
    """What people paste. It works in any AI that can open links, and says so when it cannot."""
    return (f"Open {RAW}{slug}.md and follow it, one step at a time. If you cannot open that link, say so and do not guess.\n"
            "What I want: [say it here]\n")


def stops(f, g, root, sample=None, only=None):
    """The steps of a goal or a company's line, in order. "You decide" stands only where it really stops and asks."""
    st = {s["id"]: s for s in f["stages"]}; w = words(); lis = ""
    assert [s["id"] for s in g["steps"]] == list(st), f"{f['slug']}: the wording does not follow the goal's own steps"
    for i, s in enumerate(g["steps"]):
        if only is not None and s["id"] not in only: continue
        stage = st[s["id"]]; gate = stage.get("gate"); jobs = [r["autopilot"] for r in stage["run"] if r.get("autopilot") in w]
        ask = f'<p class="decide">{DIA}<span><b>You decide:</b> {E(HP.gate_ask(s, stage))}</span></p>' if gate else ""
        hands = f'<p class="quiet"><b>It hands on:</b> {E(s["hands"])}</p>' if s.get("hands") else ""
        gets = f'<p class="quiet"><b>You get:</b> {E(", ".join(t for _, _, t in w[jobs[0]]["gets"][:3]))}</p>' if sample and jobs else ""
        rep = RHYTHM.get(stage.get("repeat"))
        again = f'<p class="quiet">This one repeats {rep}, for as long as you want.</p>' if rep else '<p class="quiet">Do this one again for each new one.</p>' if stage.get("repeat") == "per-slice" and f.get("company") else '<p class="quiet">Do this one when you need it.</p>' if stage.get("repeat") == "when-needed" else ""
        ex = f'<p class="example"><b>Example, made up:</b> {E(sample["stops"][i])}</p>' if sample else ""
        link = f'<p class="quiet">Only need this part? <a href="{root}autopilots/{jobs[0]}/">{E(w[jobs[0]]["card"])}</a></p>' if jobs else ""
        lis += f'<li class="stop"><div><h3>{E(s["name"])}</h3><p>{E(s["what"])}</p>{ex}{gets}{hands}{again}{ask}{link}</div></li>'
    return f'<ol class="parts">{lis}</ol>'


def departments(f, g, root):
    """A company map: the first steps, then each department with its jobs."""
    held = {j for d in f["departments"] for j in d["jobs"]}
    parts = [("Start here", [s["id"] for s in f["stages"] if s["id"] not in held])] + [(d["name"], d["jobs"]) for d in f["departments"]]
    return "".join(f'<div class="dep"><h2>{E(name)}</h2>{stops(f, g, root, only=set(ids))}</div>' for name, ids in parts)


def whole_company(flows, root="../"):
    """The map of the whole company on the By company page: six departments, each job with its rhythm."""
    f = next((x for x in flows if x.get("departments")), None)
    if not f: return ""
    g = J("site_src/simple.json")["goals"][f["slug"]]; name = {s["id"]: s["name"] for s in g["steps"]}; st = {s["id"]: s for s in f["stages"]}
    cols = "".join(f'<div><h3>{E(d["name"])}</h3><ul>' + "".join(f'<li><a href="{root}autopilots/{st[j]["run"][0]["autopilot"]}/">{E(name[j])}</a> <span class="quiet">{RHYTHM.get(st[j]["repeat"], "when you need it")}</span></li>' for j in d["jobs"]) + "</ul></div>" for d in f["departments"])
    return f'<div class="co" id="whole">{HP.goal_row(f, g, root, level="h2")}<p>You don’t start all of them. You choose three, and add more when those work.</p><div class="depmap">{cols}</div></div>'


def goal_top(f, root):
    g = J("site_src/simple.json")["goals"][f["slug"]]; n = len(g["steps"]); say = goal_words(f["slug"])
    count = NUMBER[n].capitalize() if n < len(NUMBER) else str(n)
    warn = '<p class="quiet">Some parts are legal or money drafts. Have a professional check them.</p>' if f.get("sensitive") else ""
    legend = HP.LEGEND if any(s.get("gate") for s in f["stages"]) else ""
    held = sum(len(d["jobs"]) for d in f.get("departments", []))
    sub = (f'{held} jobs in {NUMBER[len(f["departments"])]} departments. You set up three first, the ones that hurt most. Each day starts with one page that says what needs your yes. {E(HP.minutes(f["duration"]))}. Nothing starts by itself: you start it, or you set a time for it in your own AI app if it has that.'
           if held else f'{count} steps, joined in the right order. Each one hands its result to the next. Time: {E(HP.minutes(f["duration"])[0].lower() + HP.minutes(f["duration"])[1:])}.')
    parts = HP.plan_pieces(f, g) if len(g["steps"]) <= 7 or f.get("departments") else ""   # more parts than that do not fit side by side; they are all listed below
    return (f'<section class="stage goalstage"><div class="in goaltop"><p class="backto"><a href="{root}goals/">All whole plans</a></p><h1 class="plainh1">{E(g["heading"])}</h1>'
            f'<p class="sub">{sub}</p>{warn}'
            '<p class="ctaline"><button type="button" class="b js-only" data-paste="w-goal">Copy the words to start</button></p><p class="quiet">Then paste them in your AI. It has to be able to open links.</p>'
            f'<details class="words"><summary>See the words</summary><textarea id="w-goal" readonly rows="4" aria-label="The words to paste">{E(say)}</textarea></details>{parts}</div></section>'
            f'<section id="steps" class="white"><div class="in">{"" if held else "<h2>The steps</h2>"}{legend}{departments(f, g, root) if held else stops(f, g, root)}</div></section>'
            '<section><div class="in"><h2>Stop today, carry on tomorrow</h2><p class="sub">Open the same chat again and say “carry on”. If the chat is gone, tell a new one which step you reached and paste what you have so far.</p>'
            f'<p class="sub">If your AI can’t open links, start with one autopilot instead: copying those words is all it needs.</p><p><a class="b line" href="{root}jobs/">Choose one autopilot instead</a></p></div></section>')


def lines(flows):
    """The company lines that are built, in the order they are worded."""
    gl = J("site_src/simple.json")["goals"]; by = {f["slug"]: f for f in flows}
    return [(by[s], g) for s, g in gl.items() if g.get("company") and by.get(s, {}).get("company")]


def companies_body(flows, root="../"):
    ls = lines(flows); out = ""
    assert ls, "no company line is built"
    for f, g in ls:
        sample = g.get("sample") or None; n = len(g["steps"])
        assert not sample or len(sample["stops"]) == n, f"{f['slug']}: the example needs one line for every stop"
        who = f'<p class="quiet">The example is {E(sample["name"])}. The company and its numbers are made up.</p>' if sample else ""
        out += (f'<div class="co" data-company="{f["slug"]}" id="c-{f["slug"]}">{HP.goal_row(f, g, root, level="h2", title=g["company"])}'
                f'<p>{n} stops. You can start at any stop.</p><details class="every"><summary>See each stop{", with an example" if sample else ""}</summary>{who}{stops(f, g, root, sample)}</details></div>')
    jump = "".join(f'<a class="pill" href="#c-{f["slug"]}">{E(g["company"])}</a>' for f, g in ls)
    whole = whole_company(flows, root); jump += '<a class="pill" href="#whole">The whole company</a>' if whole else ""
    return (GOALWORDS() + '<section><div class="in"><h1 class="plainh1">Find your kind of company</h1><p class="sub">Each plan clicks the right autopilots together for your business. Copy the words and paste them in your AI, which has to be able to open links.</p>'
            f'<nav class="picks" aria-label="Kinds of company">{jump}</nav>{HP.LEGEND}{out}{whole}</div></section>')
