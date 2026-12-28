"""The plain-language pages from BUILD-PLAN-6: the Start flow (home) and the top of each pilot autopilot page.

build_site.py calls these. Wording for each job is in site_src/simple.json, per-AI steps in site_src/platforms.json.
Text inside <kbd> is a button name copied from that AI's own app, so the plain-word check skips it.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_portable as BP  # noqa: E402
E = html.escape
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

BANNED = re.compile(r"\b(skills?|judge|plug-?ins?|zip|powershell|start line|slash command|run|runs|repo|repository|catalogue|terminal)\b", re.I)
# Not checked: button names (<kbd>), the message to paste (<textarea>), names of other autopilots in the search results (class="found"),
# and anything marked class="ui" (a set label).
SKIP_IN_CHECK = re.compile(r"<(script|style|kbd|textarea)\b.*?</\1>|<ul class=\"found\".*?</ul>|<[^>]*class=\"ui\"[^>]*>.*?</[a-z0-9]+>", re.S | re.I)

# Buttons on the "Which AI" screen -> the entry in platforms.json
AIS = [("claude", "Claude", "claude", "https://claude.ai/new"), ("chatgpt", "ChatGPT", "", "https://chatgpt.com/"),
       ("gemini", "Gemini", "gemini", "https://gemini.google.com/app"), ("copilot", "Copilot", "other", "https://copilot.microsoft.com/"),
       ("other", "Something else", "other", ""), ("none", "I don't have one yet", "none", "")]
SUPPORT_ROWS = [("claude", "Claude"), ("gemini", "Gemini"), ("chatgpt-work", "ChatGPT (work)"), ("chatgpt-personal", "ChatGPT (personal)"), ("other", "Copilot and others")]


CODE_NOTE = "This job works on your own code, so use an AI that can open your project files."


def jobs():
    return J("site_src/simple.json")["jobs"]


def all_jobs(autopilots):
    """Every autopilot: the hand-written pilots, the rest worded from their own definition."""
    data = J("site_src/simple.json"); out = {j["slug"]: j for j in data["jobs"]}
    for r in autopilots:
        if r["slug"] in out: continue
        job = BP.job_for(r, data)
        # A replay with no made-up answers: the real questions, then where it stops.
        asks = [re.split(r"(?<=[.?]) ", BP.neutral(i["ask"]))[0] for i in r["inputs"] if i["required"]]
        chat = []
        for q in [q for q in asks if not BANNED.search(q)][:3] or ["What would you like done? Say it in your own words."]:
            chat += [["ai", q], ["you", "(your answer)"]]
        if any(st["checkpoint"] for st in r["steps"]): chat += [["ai", "Here is the first part. Shall I go on?"], ["you", "Yes."]]
        chat.append(["ai", "Done. Your files are ready to read."])
        out[r["slug"]] = dict(job, replay=chat)
    return out


def platforms():
    return {p["id"]: p for p in J("site_src/platforms.json")["platforms"]}


def plain_words(fragment):
    """Engineer words a reader would see (or hear) in this piece of a page."""
    t = SKIP_IN_CHECK.sub(" ", fragment)
    attrs = " ".join(re.findall(r'(?:aria-label|alt|placeholder|title)="([^"]*)"', t))
    t = html.unescape(re.sub(r"<[^>]+>", " ", t) + " " + attrs)
    return sorted({m.group(0).lower() for m in BANNED.finditer(t)})


def tested(slug, platform_id):
    """(date, way) of the newest passing real run recorded in tests/platforms/<slug>.md, else None."""
    p = os.path.join(ROOT, "tests", "platforms", slug + ".md")
    if not os.path.exists(p): return None
    best = None
    for line in open(p, encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 4 and c[0] == platform_id and re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[2]) and c[3].lower() == "pass":
            if not best or c[2] > best[0]: best = (c[2], c[1])
    return best


def switching_line():
    """The model-switching promise, only for apps where it was really tried (models.json). Empty when none was."""
    tried = [x["name"] for x in J("models.json")["platforms"] if x.get("tested")]
    if not tried: return ""
    return (f'<p class="switching"><b>Picks the right AI model for you.</b> Tested in {E(" and ".join(tried))}. '
            "In every other app it uses the model you're already on.</p>")


def step_model(step):
    """One plain line per step, with the exact model behind a toggle. Only for apps where switching was tried; else ''."""
    cfg = J("models.json")
    tried = [x for x in cfg["platforms"] if x.get("tested")]
    if not tried: return ""
    tier = step.get("model_tier") or "standard"
    say = {"fast": "a fast model for this simple step", "standard": "a standard model for this step", "deep": "a stronger model for this hard step"}[tier]
    names = "".join(f"<li>{E(x['name'])}: <code>{E(m['id'])}</code></li>" for x in tried
                    for m in cfg["models"] if m["provider"] == x["provider"] and m["tier"] == tier)
    return (f'<small class="mline">In {E(" and ".join(x["name"] for x in tried))}: uses {say}</small>'
            f'<details><summary>Which model</summary><ul>{names}<li>Other apps: the model you\'re already on</li></ul></details>')


def support_table(slug, code=False, upload=True):
    ps = platforms(); rows = ""
    for pid, label in SUPPORT_ROWS:
        t = tested(slug, pid)
        if pid == "other": paste, up = "Should work", "Not yet"
        else: paste, up = "Should work", "Should work" if ps[pid]["upload"] else "Not yet"
        if not upload: up = "Not yet"
        if t and t[1] == "paste": paste = f"Tested {t[0]}"
        if t and t[1] == "upload": up = f"Tested {t[0]}"
        rows += f'<tr><th scope="row">{E(label)}</th><td>{paste}</td><td>{up}</td></tr>'
    return (f'<h2>Which AI it works on</h2><div class="tablewrap" tabindex="0"><table class="support"><thead><tr><th scope="col">AI</th><th scope="col">Copy and paste</th>'
            f'<th scope="col">Keep it for next time</th></tr></thead><tbody>{rows}</tbody></table></div>'
            + (f'<p class="note">{CODE_NOTE}</p>' if code else "") +
            '<p class="note">“Should work” means we followed the maker’s own instructions but have not yet tried it ourselves.</p>')


def drawing(path):
    """A simple drawing of the buttons to press, in order."""
    return '<div class="path" aria-hidden="true">' + "<i>→</i>".join(f"<kbd>{E(x)}</kbd>" for x in path) + "</div>" if path else ""


def stuck(p, uid):
    items = "".join(f"<dt>{q}</dt><dd>{a} <em>Still stuck? Use copy and paste above: it needs no setup.</em></dd>" for q, a in p["stuck"])
    return f'<details class="stuck" id="{uid}"><summary>Stuck?</summary><dl>{items}</dl></details>'


def keep_block(p, job, upload=True):
    """The second way: add it to the AI once. Only for AIs that take the file."""
    pre = f'data-pid="{p["id"]}"'
    if not p["upload"] or not upload:
        return f'<div class="keep" {pre} hidden><p class="note">{p["note"]}</p>{stuck(p, "st-" + p["id"] + "-" + job["slug"])}</div>'
    steps = ""
    for n, s in enumerate(p["steps"], 1):
        steps += f'<li><span>{s}</span> <a href="#st-{p["id"]}-{job["slug"]}" data-open>Stuck?</a></li>'
    return (f'<div class="keep" {pre} hidden><details><summary>Keep it for next time</summary>'
            f'<p><a class="btn ghost" data-file href="downloads/simple/{job["slug"]}.zip" download>Download the file for your AI</a></p>'
            f'<ol>{steps}</ol>{drawing(p["path"])}<p class="note">{p["note"]}</p><p class="note">Steps last checked {p["last_checked"]}.</p>'
            f'{stuck(p, "st-" + p["id"] + "-" + job["slug"])}</details></div>')


def start_body(autopilots):
    """The home page: what do you need, which AI, one button."""
    have = {r["slug"]: r for r in autopilots}
    js = [j for j in jobs() if j["slug"] in have][:6]
    ps = platforms()
    cards = "".join(f'<a class="choice" href="?job={j["slug"]}#ai" data-job="{j["slug"]}"><b>{E(j["button"])}</b><small>You get {E(j["gets"])}.</small></a>' for j in js)
    every = "".join(f'<li hidden data-t="{E((r["title"] + " " + r["one_liner"] + " " + r["audience"]).lower())}"><a href="autopilots/{r["slug"]}/">{E(r["title"])}</a></li>' for r in autopilots)
    ais = "".join(f'<button type="button" class="choice" data-ai="{k}" data-open-url="{u}" data-pid="{pid}"><b>{E(n)}</b></button>' for k, n, pid, u in AIS)
    goes = ""
    for j in js:
        paste = open(os.path.join(ROOT, "dist", "portable", j["slug"], "paste.txt"), encoding="utf-8").read()
        keeps = "".join(keep_block(p, j) for p in ps.values())
        goes += (f'<div class="jobgo" data-job="{j["slug"]}" hidden><h2>{E(j["button"])}</h2><p class="lead">{E(j["sentence"])}</p>'
                 f'<h3>Just try it: copy and paste</h3><p><button type="button" class="btn main" data-paste="p-{j["slug"]}">Copy the message</button></p>'
                 f'<textarea id="p-{j["slug"]}" readonly aria-label="The message to paste" hidden>{E(paste)}</textarea>'
                 f'<ol class="next"><li>Open <span class="ainame">your AI</span><a class="open" target="_blank" rel="noopener" hidden> (opens in a new tab)</a>.</li>'
                 '<li>Start a new chat, paste, and send.</li><li>Answer its questions one at a time.</li></ol>'
                 '<p class="note">This is the short version: it follows the same steps without the longer guides.</p>'
                 f'{keeps}<p><a href="autopilots/{j["slug"]}/">See what it does, with an example</a></p></div>')
    other = {"slug": "any", "button": "", "sentence": ""}
    index = {s: {"button": j["button"], "sentence": j["sentence"], "upload": os.path.exists(os.path.join(ROOT, "dist", "portable", s, s + ".zip")),
                 "code": have[s]["audience"] == "developer"} for s, j in all_jobs(autopilots).items() if s in have and s not in {x["slug"] for x in js}}
    goes += (f'<div class="jobgo" data-job="any" hidden><h2></h2><p class="lead"></p><p class="note codenote" hidden>{CODE_NOTE}</p>'
             '<h3>Just try it: copy and paste</h3><p><button type="button" class="btn main" data-paste="p-any">Copy the message</button></p>'
             '<textarea id="p-any" readonly aria-label="The message to paste" hidden></textarea>'
             '<ol class="next"><li>Open <span class="ainame">your AI</span><a class="open" target="_blank" rel="noopener" hidden> (opens in a new tab)</a>.</li>'
             '<li>Start a new chat, paste, and send.</li><li>Answer its questions one at a time.</li></ol>'
             '<p class="note">This is the short version: it follows the same steps without the longer guides.</p>'
             f'{"".join(keep_block(p, other) for p in ps.values())}<p><a class="seeit" href="#">See what it does, with an example</a></p></div>')
    data = json.dumps(index, ensure_ascii=False).replace("<", chr(92) + "u003c")
    return (f'<script type="application/json" id="jobs">{data}</script>'
            f'<div class="start"><section id="job" class="screen"><h1>What do you need done?</h1><p class="lead">Pick a job, pick your AI, and start. Free, no setup needed.</p><p class="onefile"><a href="get/">Get everything in one file</a></p><div class="choices">{cards}</div>'
            '<label class="find">Or type what you need<input id="need" type="search" autocomplete="off" placeholder="For example: invoices, interview, logo"></label>'
            f'<ul class="found" aria-live="polite">{every}</ul><p class="none" hidden>Nothing matches yet. <a href="browse.html#autopilots">Browse everything</a>.</p></section>'
            f'<section id="ai" class="screen"><p class="back"><a href="./" data-back="job">← Change the job</a></p><h2>Which AI do you use?</h2><div class="choices small">{ais}</div>'
            '<div id="kind" hidden><h3>Personal or work account?</h3><div class="choices small"><button type="button" class="choice" data-pid="chatgpt-personal"><b>Personal</b></button>'
            '<button type="button" class="choice" data-pid="chatgpt-work"><b>Work</b></button></div></div></section>'
            f'<section id="go" class="screen"><p class="back"><a href="#ai" data-back="ai">← Change your AI</a></p>{goes}</section>'
            '<p class="more"><a href="watch/">Watch an autopilot work</a> · <a href="browse.html">Browse everything</a></p></div>')


# The message for people whose AI takes no files: it opens the master instructions itself.
ONE_MESSAGE = ("Open https://raw.githubusercontent.com/Hitendra1632/skillworld/main/master/SKILL.md and follow it for what I ask next. "
               "If you cannot open that link, say so and do not guess: I will copy the job from https://hitendra1632.github.io/skillworld/ instead. "
               "What I need: [say it here]")


def tested_apps():
    """[(app, what we can honestly say)] for the one-file download, from tests/platforms/skillworld.md."""
    out = []
    for pid, label in (("claude-code", "Claude Code"), ("claude", "Claude"), ("gemini", "Gemini"), ("chatgpt-work", "ChatGPT (work)"), ("other", "Copilot and others")):
        t = tested("skillworld", pid)
        out.append((label, f"Tested {t[0]}" if t else "Not tested"))
    return out


def get_body():
    """The page for the one file: download, per-app steps, a message to copy, and what was tried."""
    ps = platforms(); steps = ""
    for pid in ("claude", "gemini", "chatgpt-work"):
        p = ps[pid]
        lis = "".join(f"<li><span>{s.replace('Download the file for your AI', 'Download everything')}</span></li>" for s in p["steps"])
        steps += f'<details><summary>{E(p["name"])}</summary><ol>{lis}</ol>{drawing(p["path"])}<p class="note">{p["note"]}</p><p class="note">Steps last checked {p["last_checked"]}.</p></details>'
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td>{E(w)}</td></tr>' for a, w in tested_apps())
    return ('<div class="wrap start onepage"><p class="back"><a href="../">← Home</a></p><h1>Get everything in one file</h1>'
            '<p class="lead">Add it to your AI once. Then say what you need, and it gets the right job for you.</p>'
            '<p><a class="btn main" href="../downloads/skillworld.zip" download>Download everything</a></p>'
            '<p class="note">New and better jobs reach you with no new download, when your AI can open links. When it cannot, it uses the copy inside.</p>'
            f'<h2>Add it to your AI</h2>{steps}'
            '<h2>No place to add files?</h2><p>Copy this, paste it into a new chat, and say what you need at the end.</p>'
            f'<textarea id="one" readonly rows="6" aria-label="The message to paste">{E(ONE_MESSAGE)}</textarea>'
            '<p><button type="button" class="btn ghost" data-copy="one">Copy this</button></p>'
            '<p class="note">If your AI cannot open links, pick your job on the home page and copy the message there.</p>'
            f'<h2>What we have tried</h2><div class="tablewrap" tabindex="0"><table class="support"><tbody>{rows}</tbody></table></div>'
            '<p class="note">“Not tested” means we have not tried it there ourselves.</p>'
            '<details class="more dev"><summary>For developers</summary><p><a href="../downloads/skillworld.md" download>One plain text file</a> (your AI must be able to open links).</p>'
            '<p>Claude Code, on macOS or Linux:</p><pre class="try">curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --master</pre></details></div>'
            '<script>document.querySelector("[data-copy]").addEventListener("click",function(){var b=this,t=document.getElementById(b.dataset.copy);'
            'var ok=function(){b.textContent="Copied"};var hand=function(){t.select();b.textContent="Press Ctrl or Cmd and C"};'
            'if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(ok,hand);else hand()})</script>')


def examples(slug, outputs):
    """[(file name, first lines)] from the made-up example, finished files first."""
    d = os.path.join(ROOT, "autopilots", slug, "examples")
    if not os.path.isdir(d): return []
    have = [f for f in os.listdir(d) if f not in ("input.md", "RUN-NOTES.md") and not f.endswith(".html") and os.path.isfile(os.path.join(d, f))]
    have.sort(key=lambda f: (f.endswith(".json"), next((i for i, o in enumerate(outputs) if f.startswith(o.rsplit(".", 1)[0])), 99), f))
    out = []
    for f in have[:3]:
        lines = [re.sub(r"[#*_`>]", "", l).strip().strip("|").replace("|", " · ").strip() for l in open(os.path.join(d, f), encoding="utf-8", errors="replace")]
        out.append((f, [l for l in lines if l and set(l) - set("-: ·") and not BANNED.search(l) and not l.startswith("(")][:6]))
    return out


# said on the page itself, for jobs that need more than a chat window
NEEDS_NOTE = {"make-a-documentary": "Making the film needs a computer with Python and ffmpeg (free programs that draw and save video). "
                                    "In ChatGPT or Gemini you get the script, the timing table, the picture list and the credits, not a film."}


def sample_film(slug, root):
    """A short finished film with its picture credits beside it, when docs/samples/ has one. Silent: the draft voice is not for publishing."""
    if not os.path.exists(os.path.join(root, "docs", "samples", slug + ".mp4")): return ""
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(os.path.join(root, "autopilots", slug, "examples", "credits.md"), encoding="utf-8") if l.startswith("| P")]
    lis = "".join(f'<li><a href="{E(r[-1])}">{E(r[1])}</a>: {E(r[2])} ({E(r[3])})</li>' for r in rows)
    return (f'<div class="sample"><h2>A finished example film</h2><video controls preload="none" playsinline poster="sample.jpg" src="sample.mp4"></video>'
            f'<p class="note">Made by this autopilot from a made-up request. Shown without sound, with captions. Pictures:</p><ul>{lis}</ul></div>')


def autopilot_top(rc, job, root):
    """One sentence, how it moves, what you get, a replay and the button."""
    n = sum(1 for i in rc["inputs"] if i["required"])
    boxes = [f"You answer {n} question{'' if n == 1 else 's'}", "AI does the work", "You check it", "You get your files"]
    flow = '<ol class="four">' + "".join(f"<li>{E(b)}</li>" for b in boxes) + "</ol>"
    prev = "".join(f'<figure><figcaption><span class="ui">{E(f)}</span> <em>Example</em></figcaption>' + "".join(f"<p>{E(l)}</p>" for l in ls) + "</figure>" for f, ls in examples(rc["slug"], rc["outputs"]))
    chat = "".join(f'<li class="{w}"><span>{"AI" if w == "ai" else "You"}:</span> {E(t)}</li>' for w, t in job["replay"])
    what = f'<h2>What you get</h2><div class="previews">{prev}</div>' if prev else (
        '<h2>What you get</h2><ul>' + "".join(f'<li><span class="ui">{E(o)}</span></li>' for o in rc["outputs"]) + "</ul>")
    if os.path.exists(os.path.join(ROOT, "autopilots", rc["slug"], "examples", "launch.html")):
        what += '<p><a href="example.html">Open the finished example page</a></p>'
    if os.path.exists(os.path.join(ROOT, "viewer", "samples", rc["slug"] + ".jsonl")):
        what += f'<p><a href="{root}watch/?sample={rc["slug"]}">Watch a sample of it working</a></p>'
    if rc["slug"] in NEEDS_NOTE: what = f'<p class="note"><b>{E(NEEDS_NOTE[rc["slug"]])}</b></p>' + what
    what += sample_film(rc["slug"], ROOT)
    title = job["button"] if BANNED.search(rc["title"]) else rc["title"]
    upload = os.path.exists(os.path.join(ROOT, "dist", "portable", rc["slug"], rc["slug"] + ".zip"))
    return (f'<h1>{E(title)}</h1><p class="lead">{E(job["sentence"])}</p>'
            f'<p class="gocta"><a class="btn main" href="{root}?job={rc["slug"]}#ai">Start this job</a></p>'
            f'<p class="note">An autopilot is a ready-made plan your AI follows.</p>{flow}<p><a href="#how">See every step</a></p>'
            f'{what}'
            f'<h2>Watch how it goes</h2><div class="replay" data-replay><p><span class="ui">Example run</span>, about 30 seconds. '
            f'<button type="button" class="btn ghost" data-play aria-pressed="false">Play</button></p><ol>{chat}</ol></div>'
            f'<p><a class="btn main" href="{root}?job={rc["slug"]}#ai">Start this job</a></p>{switching_line()}{support_table(rc["slug"], rc["audience"] == "developer", upload)}')
