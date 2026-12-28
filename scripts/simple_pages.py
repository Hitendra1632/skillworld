"""The plain-language pages from BUILD-PLAN-6: the top of each autopilot page and the one-file page. The home page is home_page.py.

build_site.py calls these. Wording for each job is in site_src/simple.json, per-AI steps in site_src/platforms.json.
Text inside <kbd> is a button name copied from that AI's own app, so the plain-word check skips it.
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_portable as BP  # noqa: E402
E = html.escape
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

# Never said to visitors on the plain pages.
BANNED_NEW = re.compile(r"\b(autopilots?|workflows?|orchestrations?|agents?|llms?|models?|prompts?|verifier)\b", re.I)
BANNED = re.compile(r"\b(skills?|judge|plug-?ins?|zip|powershell|start line|slash command|run|runs|repo|repository|catalogue|terminal)\b", re.I)
# Not checked: button names (<kbd>), the message to paste (<textarea>), names of other autopilots in the search results (class="found"),
# and anything marked class="ui" (a set label).
SKIP_IN_CHECK = re.compile(r"<(script|style|kbd|textarea)\b.*?</\1>|<ul class=\"found\".*?</ul>|<[^>]*class=\"ui\"[^>]*>.*?</[a-z0-9]+>", re.S | re.I)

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


def plain_words(fragment, new=False):
    """Engineer words a reader would see (or hear) in this piece of a page. new=True adds the words the new pages never use."""
    t = SKIP_IN_CHECK.sub(" ", fragment)
    attrs = " ".join(re.findall(r'(?:aria-label|alt|placeholder|title)="([^"]*)"', t))
    t = html.unescape(re.sub(r"<[^>]+>", " ", t) + " " + attrs)
    return sorted({m.group(0).lower() for r in ((BANNED, BANNED_NEW) if new else (BANNED,)) for m in r.finditer(t)})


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
    """A short finished film with its picture credits beside it, when docs/samples/ has one."""
    if not os.path.exists(os.path.join(root, "docs", "samples", slug + ".mp4")): return ""
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in open(os.path.join(root, "autopilots", slug, "examples", "credits.md"), encoding="utf-8") if l.startswith("| P")]
    lis = "".join(f'<li><a href="{E(r[-1])}">{E(r[1])}</a>: {E(r[2])} ({E(r[3])})</li>' for r in rows)
    return (f'<div class="sample"><h2>A finished example film</h2><video controls preload="none" playsinline poster="sample.jpg" src="sample.mp4"></video>'
            f'<p class="note">Made by this job from a made-up request. The voice is computer-generated. Pictures:</p><ul>{lis}</ul><p><a href="../../samples/">See more sample videos</a></p></div>')


def samples_body():
    """Short videos made with skillworld's film skill: each with what it is, its pictures and its sources."""
    cards = ""
    for v in J("site_src/videos.json"):
        pics = "".join("<li>" + (f'<a class="ui" href="{E(x["url"])}">{E(x["text"])}</a>' if x.get("url") else f'<span class="ui">{E(x["text"])}</span>') + "</li>" for x in v["pictures"])
        srcs = "".join(f'<li><a class="ui" href="{E(u)}">{E(u.split("//", 1)[1].split("/")[0].removeprefix("www."))}</a></li>' for u in v["sources"])
        cards += (f'<article class="vid" id="{v["slug"]}"><video controls preload="none" playsinline poster="{v["slug"]}.jpg" src="{v["slug"]}.mp4" aria-label="{E(v["title"])}"></video>'
                  f'<h2><span class="ui">{E(v["title"])}</span></h2><p class="kind"><span class="ui">{E(v["kind"])}</span>, {v["seconds"]} seconds</p>'
                  f'<p><span class="ui">{E(v["about"])}</span></p>'
                  f'<details><summary>Pictures and sources</summary><ul>{pics}</ul><p>Facts from:</p><ul>{srcs}</ul></details></article>')
    return ('<div class="samples"><h1 class="plainh1">Sample videos</h1>'
            '<p class="sub">Upright videos made by AI with skillworld. The voices are computer-generated, and every picture is free to use or drawn for the video.</p>'
            '<p><a class="b" href="../autopilots/make-a-documentary/">Make your own</a></p>'
            f'<div class="vids">{cards}</div>'
            '<p>Made with the <a class="ui" href="../skills/cinematic-film/">cinematic-film skill</a>, which the <a href="../autopilots/make-a-documentary/">Make a documentary</a> job uses. '
            'Making a film needs a computer with Python and ffmpeg (free programs that draw and save video).</p></div>')


def job_example(rc, job, root):
    """A real made-up run of this job: the first lines of its files, how the talk goes, and where it was tried."""
    prev = "".join(f'<figure><figcaption><span class="ui">{E(f)}</span> <em>Example</em></figcaption>' + "".join(f'<p><span class="ui">{E(l)}</span></p>' for l in ls) + "</figure>" for f, ls in examples(rc["slug"], rc["outputs"]))
    chat = "".join(f'<li class="{w}"><b>{"AI" if w == "ai" else "You"}:</b> <span class="ui">{E(t)}</span></li>' for w, t in job["replay"])
    what = f'<h2>What you get</h2><p class="sub">The first lines of a made-up example.</p><div class="previews">{prev}</div>' if prev else (
        '<h2>What you get</h2><p class="sub">Example names of the files.</p><ul>' + "".join(f'<li><span class="ui">{E(o)}</span></li>' for o in rc["outputs"]) + "</ul>")
    if os.path.exists(os.path.join(ROOT, "autopilots", rc["slug"], "examples", "launch.html")):
        what += '<p><a href="example.html">Open the finished example page</a></p>'
    if os.path.exists(os.path.join(ROOT, "viewer", "samples", rc["slug"] + ".jsonl")):
        what += f'<p><a href="{root}watch/?sample={rc["slug"]}">Watch an example, part by part</a></p>'
    if rc["slug"] in NEEDS_NOTE: what = f'<p class="note"><b>{E(NEEDS_NOTE[rc["slug"]])}</b></p>' + what
    what += sample_film(rc["slug"], ROOT)
    return (f'{what}<h3>How the talk goes</h3><div class="replay" data-replay><p>About 30 seconds. '
            f'<button type="button" class="btn ghost" data-play aria-pressed="false">Play</button></p><ol>{chat}</ol></div>')
