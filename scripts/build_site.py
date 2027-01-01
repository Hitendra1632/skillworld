#!/usr/bin/env python3
"""Build the static website into site/ (plain HTML/CSS/JS, no build tooling, standard library only).

Inputs : data/*.json, CHANGELOG.md, curation.json, dist/zips, dist/packs, skills/**/SKILL.md, site_src/*
Outputs: site/index.html, site/skills/<slug>/index.html, site/downloads/*.zip (+ bundles, checksums.txt),
         site/install.sh, site/install.ps1, site/skills.json, site/sitemap.xml, site/robots.txt
"""
import ast, datetime as dt, difflib, fnmatch, glob, hashlib, html, json, os, re, shutil, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import home_page as HP  # noqa: E402
import plain_pages as PP  # noqa: E402
import simple_pages as SP  # noqa: E402
SITE = os.path.join(ROOT, "site")
SRC = os.path.join(ROOT, "site_src")
REPO = "https://github.com/Hitendra1632/skillworld"
BASE = "https://hitendra1632.github.io/skillworld"
J = lambda p: json.load(open(os.path.join(ROOT, p)))
E = html.escape
Q = '"'

FORBIDDEN_VERTICALS = {"offensive-security", "malware", "pentest", "exploit"}
FORBIDDEN_WORDS = re.compile(r"\b(malware|ransomware|keylogger|credential[- ]harvest|phishing kit|botnet)\b", re.I)

# Order shown on the home page: everyday jobs first, developer topics last.
VERTICAL_ORDER = ["writing", "docs-office", "productivity", "career", "marketing-growth", "seo-ai-search", "design-frontend",
                  "media", "data-ai", "finance-legal", "education", "science-research", "product-strategy", "agents-skills",
                  "engineering", "mobile", "devops-cloud", "security", "gamedev", "robotics"]

GROUPS = [
    ("write", "Writing and documents", "Letters, reports, slides, spreadsheets, résumés.", ["writing", "docs-office", "productivity", "career", "finance-legal"],
     '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6"/>'),
    ("grow", "Marketing and SEO", "Campaigns, content plans, search rankings.", ["marketing-growth", "seo-ai-search"],
     '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>'),
    ("create", "Design and media", "Interfaces, images, video, brand.", ["design-frontend", "media"],
     '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>'),
    ("think", "Data, AI and research", "Analysis, science, agents, automation.", ["data-ai", "science-research", "agents-skills"],
     '<path d="M5 20V11M12 20V4M19 20v-6"/>'),
    ("biz", "Business and learning", "Product thinking, teaching, curriculum.", ["product-strategy", "education"],
     '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>'),
    ("dev", "Software and engineering", "Code, mobile, cloud, security, games, robots.", ["engineering", "mobile", "devops-cloud", "security", "gamedev", "robotics"],
     '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>'),
]
V2G = {v: g[0] for g in GROUPS for v in g[3]}

V_ICON = {
    "engineering": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    "design-frontend": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "data-ai": '<path d="M5 20V11M12 20V4M19 20v-6"/>',
    "marketing-growth": '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
    "mobile": '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
    "product-strategy": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/>',
    "science-research": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3"/>',
    "seo-ai-search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "agents-skills": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
    "devops-cloud": '<path d="M7 18a4 4 0 010-8 5 5 0 019.5-1A4 4 0 0117 18z"/>',
    "media": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>',
    "security": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
    "docs-office": '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6"/>',
    "education": '<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2 9 2 12 0v-5"/>',
    "productivity": '<path d="M4 7l2 2 3-4M4 17l2 2 3-4M13 8h7M13 18h7"/>',
    "writing": '<path d="M4 20l4-1 11-11-3-3L5 16zM14 6l3 3"/>',
    "gamedev": '<rect x="3" y="8" width="18" height="10" rx="4"/><path d="M8 11v4M6 13h4M16 12h.01M18 14h.01"/>',
    "robotics": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 8V4M9 13h.01M15 13h.01M9 16h6"/>',
    "finance-legal": '<path d="M12 4v16M6 20h12M4 8h16M7 8l-3 7a3 3 0 006 0zM17 8l-3 7a3 3 0 006 0z"/>',
    "career": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 13h18"/>',
}

def svg(inner, size=""):
    sz = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 24 24"{sz} fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'

I_DL = svg('<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>')
I_COPY = svg('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 00-2-2H6a2 2 0 00-2 2v8a2 2 0 002 2h2"/>')
I_SEARCH = svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>')
I_MOON = svg('<path d="M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z"/>')
I_SUN = svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>')
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="currentColor"/><path d="M16 6l2.6 7.4L26 16l-7.4 2.6L16 26l-2.6-7.4L6 16l7.4-2.6z" fill="var(--acc-ink)"/></svg>'

def vertical_titles():
    src = open(os.path.join(ROOT, "scripts", "evaluate.py")).read()
    a = src.index("VERTICALS = ["); b = src.index("\n]\n", a) + 2
    return {v[0]: v[1] for v in ast.literal_eval(src[a + len("VERTICALS = "):b])}

# ---------- small safe markdown (for untrusted SKILL.md): everything is escaped first ----------
def safe_md(text, max_lines=700):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    lines = text.splitlines()[:max_lines]
    def inline(x):
        x = E(x)
        x = re.sub(r"`([^`]+)`", r"<code>\1</code>", x)
        x = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", x)
        x = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<i>\1</i>", x)
        x = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="nofollow noopener ugc">\1</a>', x)
        return x
    out, para, lst, fence = [], [], None, None
    def flush():
        nonlocal para, lst
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"</{lst}>"); lst = None
    for line in lines:
        if line.strip().startswith("```"):
            if fence is None: flush(); fence = []
            else: out.append("<pre><code>" + E("\n".join(fence)) + "</code></pre>"); fence = None
            continue
        if fence is not None: fence.append(line); continue
        if not line.strip(): flush(); continue
        m = re.match(r"(#{1,6})\s+(.*)", line)
        if m: flush(); n = min(len(m.group(1)) + 1, 5); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
        m = re.match(r"\s*(\d+\.|[-*])\s+(.*)", line)
        if m:
            kind = "ol" if m.group(1)[0].isdigit() else "ul"
            if lst != kind:
                if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
                if lst: out.append(f"</{lst}>")
                out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        if lst: out.append(f"</{lst}>"); lst = None
        para.append(line.strip())
    if fence is not None: out.append("<pre><code>" + E("\n".join(fence)) + "</code></pre>")
    flush()
    return "\n".join(out)

def stars_fmt(n):
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)

def sentences(desc):
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", desc)) if len(p.strip()) >= 18]
    return [p[:220] for p in parts[:5]]

# ---------- page shell ----------
THEME_JS = "document.documentElement.classList.add('js');(function(){try{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t)}catch(e){document.documentElement.setAttribute('data-theme','light')}})()"
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%238a1a2c'/%3E%3Cpath d='M16 5l2.8 8.2L27 16l-8.2 2.8L16 27l-2.8-8.2L5 16l8.2-2.8z' fill='%23fff'/%3E%3C/svg%3E"

def fonts_html(root):
    # Fonts are self-hosted (site_src/fonts); preload the two used above the fold.
    return (f'<link rel="icon" href="{FAVICON}">'
            f'<link rel="preload" href="{root}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="preload" href="{root}fonts/inter.woff2" as="font" type="font/woff2" crossorigin>')
FOOT = ""
N_SKILLS = 0
PRERENDER = 24   # cards in the HTML; the rest are added from skills.json by app.js (keeps the DOM small)

VIEWS = [("autopilots", "jobs", "Jobs"), ("workflows", "workflows", "Workflows"), ("browse", "skills", "Single skills"), ("install", "help", "Install and help")]

def views_nav(root, path):
    """The same tabs on every page but the Start flow. On browse.html app.js marks the open one; elsewhere the page's folder does."""
    here = {"autopilots": "jobs", "workflows": "workflows", "skills": "skills"}.get(path.split("/")[0], "")
    base = "" if path == "browse.html" else f"{root}browse.html"
    links = ""
    for h, v, label in VIEWS:
        on = ' aria-current="true"' if v == here else ""
        links += f'<a href="{base}#{h}" data-view="{v}"{on}>{label}</a>'
    return f'<nav class="views" aria-label="Main">{links}</nav>'

def site_header(root, path):
    """The same four links on every page. On the home page they jump down it."""
    here = {"autopilots": "jobs", "jobs": "jobs", "workflows": "goals", "goals": "goals", "companies": "goals", "get": "file"}.get(path.split("/")[0], "")
    home = not path; at = lambda a, b: a if home else root + b
    links = "".join(f'<a href="{h}"{" aria-current=" + Q + "page" + Q if k == here and k else ""}>{t}</a>' for k, h, t in
                    (("", at("#how", "#how"), "How it works"), ("jobs", at("#jobs", "jobs/"), '<span class="lg">All jobs</span><span class="sm">Jobs</span>'),
                     ("goals", at("#goals", "goals/"), '<span class="lg">Bigger goals</span><span class="sm">Goals</span>'), ("file", at("#file", "get/"), "One file")))
    return f'<header class="p"><a class="word" href="{root or "./"}">skillworld</a><nav aria-label="Main">{links}</nav></header>'

def site_footer(root):
    return ('<footer class="p"><div class="row"><p>skillworld is free. Every skill keeps its author’s name and licence.<br>'
            f'<span id="foot">{E(FOOT.split(" · ")[0])}</span> · <a href="{root}samples/">Sample videos</a> · <button id="theme" type="button">Light or dark</button></p>'
            f'<p><b>For developers:</b> <a href="{root}browse.html#browse">all {N_SKILLS} skills and scores</a> · <a href="{REPO}/blob/main/METHODOLOGY.md">how we score</a> · <a href="{REPO}">GitHub</a></p></div></footer>')

def page(title, desc, body, root, path, scripts=("app.js", "start.js"), plain=False, dev=False):
    """plain=True is the plain layout with its own small stylesheet. dev=True adds the older styles that the part for developers needs."""
    canon = f"{BASE}/{path}"
    nav = site_header(root, path) + (views_nav(root, path) if path == "browse.html" or path.startswith("skills/") else "")
    return (f'<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">'
            f'<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">'
            f'<meta property="og:image" content="{BASE}/share.jpg"><meta property="og:image:alt" content="Say what you need done. Your AI gets the best way to do it."><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#fbf9f6">'
            f'<script>{THEME_JS}</script>{fonts_html(root)}<link rel="stylesheet" href="{root}{"plain" if plain and not dev else "style"}.css"></head><body{" class=" + Q + "plain" + Q if plain else ""}>'
            f'<a class="skip" href="#main">Skip to content</a>{nav}<main id="main">{body}</main>{site_footer(root)}' + "".join(f'<script src="{root}{s}" defer></script>' for s in scripts) + '</body></html>')

SAMPLES_LINK = '<p class="note"><a href="{root}samples/">Watch videos made with this skill</a></p>'

# ---------- install block ----------
def mock(kind, nm="skill-name"):
    nm = E(nm)
    if kind == 1: return '<div class="shot" aria-hidden="true"><div class="row hl">⬇ ' + nm + '.zip</div><div class="row">Downloads</div></div>'
    if kind == 2: return '<div class="shot" aria-hidden="true"><div class="row">Settings</div><div class="row hl">Plugins → Add → Upload plugin</div></div>'
    return '<div class="shot" aria-hidden="true"><div class="row hl">' + nm + ' <span style="margin-left:auto;background:var(--ok);color:var(--ok-ink);border-radius:99px;padding:1px 10px">On</span></div><div class="row">Claude uses it when it fits</div></div>'

def cmd(text):
    return f'<div class="cmd"><code>{E(text)}</code><button type="button" data-copy="{E(text)}">{I_COPY}<span>Copy</span></button></div>'

def install_block(s=None, packs=(), bundle_info=(), root=""):
    uid = s["slug"] if s else "home"
    sh = f"curl -fsSL {BASE}/install.sh | bash -s -- "
    if s:
        if s["zip"]:
            zip_btn = f'<a class="btn" data-dl href="{root}downloads/{s["slug"]}.zip" download>{I_DL}<span>Download .zip</span></a>'
        else:
            zip_btn = f'<p class="note"><b>No one-click download for this one</b> ({E(s["nozip_reason"])}). <a href="{s["folder"]}">Get it on GitHub</a>.</p>'
        dev = ('<p class="note"><b>Heads up:</b> this skill is built for developers and needs a terminal, so it may not fully work inside the Claude app. The <b>Claude Code</b> tab is the better route.</p>' if s["level"] == "engineer" else "")
        app_first = f'<div style="margin:16px 0">{zip_btn}</div>{dev}'
        code1 = cmd(sh + s["slug"]) if s["zip"] else '<p class="note">Install by hand from the GitHub folder: copy it into <code>~/.claude/skills/</code>.</p>'
        manual = (f'<details class="more"><summary>Prefer to do it by hand?</summary><p>Unzip <code>{E(s["slug"])}.zip</code> into <code>~/.claude/skills/</code> (every project) '
                  'or <code>.claude/skills/</code> inside one project. Restart Claude Code and it is ready.</p></details>')
        win = cmd(f"irm {BASE}/install.ps1 -OutFile install.ps1; .\\install.ps1 {s['slug']}") if s["zip"] else ""
    else:
        app_first = '<p>Open a skill under <a href="#browse">Single skills</a> and press <b>Download .zip</b>. Do not unzip the file; Claude wants it as it is.</p>'
        code1 = cmd(sh + "--autopilot launch-a-product") + '<p class="note">Or install a single skill:</p>' + cmd(sh + "<skill-name>")
        manual = ('<details class="more"><summary>Prefer to do it by hand?</summary><p>Unzip a skill into <code>~/.claude/skills/</code> (every project) or '
                  '<code>.claude/skills/</code> inside one project. Restart Claude Code and it is ready.</p></details>')
        win = cmd(f"irm {BASE}/install.ps1 -OutFile install.ps1; .\\install.ps1 <skill-name>")
    app = (f'<div id="p1-{uid}" role="tabpanel" aria-labelledby="t1-{uid}" class="panel"><h3>Add it to the Claude app</h3>{app_first}'
           f'<div class="ol"><div>{mock(1, uid if s else "skill-name")}<b>1. Download</b><small>Press Download .zip. Keep the file as a ZIP.</small></div>'
           f'<div>{mock(2)}<b>2. Upload it</b><small>In Claude, open Plugins (or Customize → Skills), choose Add → Upload plugin, and pick the ZIP.</small></div>'
           f'<div>{mock(3, uid if s else "skill-name")}<b>3. Switch it on</b><small>Done. Claude uses it automatically when the job comes up. Say its name to be sure.</small></div></div>'
           f'<p class="note">First time? Turn on <b>Code execution and file creation</b> in Settings → Capabilities. On Team and Enterprise plans an owner may need to allow skills first. '
           f'<a href="https://support.claude.com/en/articles/12512180-use-skills-in-claude">Official guide</a>.</p></div>')
    code = (f'<div id="p2-{uid}" role="tabpanel" aria-labelledby="t2-{uid}" class="panel" hidden><h3>Install in Claude Code</h3>'
            f'<p>Paste this in your terminal (macOS or Linux). It checks the download, then puts the autopilot or skill in <code>~/.claude/skills/</code>.</p>{code1}'
            f'<p class="note">On Windows, use PowerShell:</p>{win}{manual}</div>')
    if s:
        allp = (f'<div id="p3-{uid}" role="tabpanel" aria-labelledby="t3-{uid}" class="panel" hidden><h3>Want a whole set?</h3>'
                f'<p>Grab the <a href="{root}downloads/bundles/top-25.zip">Starter pack (top 25)</a>, or see <a href="{root}browse.html#install">the home page</a> for one-line commands for a category or the full catalogue.</p></div>')
    else:
        packs_html = "".join(f'<li><a href="downloads/packs/{p["slug"]}.zip"><b>{E(p["name"])}</b></a>: {E(p["for"])}</li>' for p in packs)
        vb = "".join(f'<a class="chip" style="text-decoration:none" href="downloads/bundles/{k}.zip">{E(t)} ({n})</a>' for k, t, n in bundle_info)
        allp = (f'<div id="p3-{uid}" role="tabpanel" aria-labelledby="t3-{uid}" class="panel" hidden><h3>Start with the Starter pack</h3>'
                f'<p>25 of our best skills that anyone can use, in one download. For Claude Code, unzip it into <code>~/.claude/skills/</code> or run:</p>'
                f'{cmd(sh + "--bundle top-25")}<p><a class="btn" data-dl href="downloads/bundles/top-25.zip">{I_DL}<span>Download the Starter pack</span></a></p>'
                f'<p>Want everything? One command installs the full catalogue (it can take a minute):</p>{cmd(sh + "--all")}'
                f'<details class="more"><summary>Starter packs by role (for the Claude app)</summary><p class="note">Unzip, then upload each skill ZIP inside to Claude.</p><ul>{packs_html}</ul></details>'
                f'<details class="more"><summary>Bundles by category</summary><div class="chips" style="justify-content:flex-start">{vb}</div>'
                f'<p class="note">Install one with <code>--bundle &lt;category-key&gt;</code>, for example <code>--bundle writing</code>.</p></details></div>')
    tabs = (f'<div class="tabs" role="tablist" aria-label="Install method"><button class="tab" role="tab" id="t1-{uid}" aria-selected="true" aria-controls="p1-{uid}" type="button">Claude app</button>'
            f'<button class="tab" role="tab" id="t2-{uid}" aria-selected="false" tabindex="-1" aria-controls="p2-{uid}" type="button">Claude Code</button>'
            f'<button class="tab" role="tab" id="t3-{uid}" aria-selected="false" tabindex="-1" aria-controls="p3-{uid}" type="button">Everything at once</button></div>')
    return tabs + app + code + allp

def load_changelog():
    txt = open(os.path.join(ROOT, "CHANGELOG.md")).read()
    out = []
    for sec in re.split(r"^## ", txt, flags=re.M)[1:]:
        head, _, rest = sec.partition("\n")
        out.append((head.strip(), [l[2:].strip() for l in rest.splitlines() if l.startswith("- ")]))
    return out

def used_in(r, in_autopilots, root):
    rs = in_autopilots.get(r["name"], [])
    if not rs: return ""
    li = "".join(f'<li><a href="{root}autopilots/{x["slug"]}/">{E(x["title"])}</a></li>' for x in rs)
    return f'<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Used in these autopilots</h3><ul class="news">{li}</ul></div>'


def section_plugin(path, sid, title, rs):
    """One Claude plugin ZIP holding every autopilot of a section: conductors, the judge, the connect helper and each skill once.
    Merged from the ZIPs already built (same files, same licences). Deterministic bytes. Returns the number of skills inside."""
    cdir = os.path.join(ROOT, "dist", "autopilots", "conductors")
    zips = [os.path.join(ROOT, r["conductor_zip"]) for r in rs] + [os.path.join(cdir, "autopilot-judge.zip"), os.path.join(cdir, "autopilot-connect.zip")]
    zips += [os.path.join(ROOT, "dist", "zips", n + ".zip") for n in sorted({n for r in rs for n in r["skills"]})]
    files = {".claude-plugin/plugin.json": (json.dumps({"name": f"skillworld-{sid}", "version": "1.0.0", "description": f"{title}: {len(rs)} skillworld autopilots and the skills they use."[:200],
                                                        "author": {"name": "skillworld", "url": BASE}}, indent=2).encode(), 0o644 << 16)}
    for z in zips:
        with zipfile.ZipFile(z) as src:
            for i in src.infolist():
                if not i.is_dir(): files["skills/" + i.filename] = (src.read(i), i.external_attr)
    size = sum(len(d) for d, _ in files.values())
    assert len(files) <= 5000 and size <= 200 * 1024 * 1024, f"section {sid} is over the Claude plugin upload limit: {len(files)} files, {size} bytes"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as out:
        for name in sorted(files):
            zi = zipfile.ZipInfo(name, (2020, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = files[name][1]
            out.writestr(zi, files[name][0])
    return len(zips)

# The order a person would do the jobs in, per section: (what you are doing, autopilot, what you then have).
JOURNEYS = {
  "start-and-validate": [("Check the idea", "validate-an-idea", "a go or no-go"), ("Talk to people", "customer-interview-kit", "what they really need"), ("Look around", "competitor-teardown", "your open space"), ("Write it down", "prd-from-rough-idea", "a plan to build from"), ("Hire", "hire-someone", "a job post and interview kit"), ("Write it down once", "write-down-a-process", "a guide and checklist"), ("Add a person", "new-hire-onboarding", "their first 30 days")],
  "launch-and-sell": [("Launch", "launch-a-product", "page, posts and pitch"), ("Set a price", "pricing-page", "plans and a price page"), ("Find buyers", "prospect-list-to-first-meetings", "a list and drafts"), ("Answer them", "answer-new-leads", "replies and follow-ups"), ("Close", "win-a-client", "a proposal"), ("Price a job", "quote-a-job", "a quote and follow-ups"), ("Bid", "answer-a-tender", "a checked tender response"), ("Get paid", "chase-unpaid-invoices", "reminders and a plan"), ("Check the bank", "match-bank-to-records", "what matches and what is missing")],
  "market-and-grow": [("Fix your site", "seo-site-audit", "a fix list"), ("Be found nearby", "get-found-locally", "profile text and posts"), ("Be named by AI", "show-up-in-ai-answers", "who gets named, and fixes"), ("Plan it", "marketing-plan-90-days", "13 weeks of actions"), ("Publish", "content-week", "a week of content"), ("Collect emails", "lead-magnet-and-signup-page", "a sign-up page"), ("Get talked about", "work-with-creators", "a creator shortlist and brief"), ("Help buyers", "customer-support-desk", "answers ready to send"), ("Fill the diary", "cut-no-shows", "rules and reminders"), ("Listen", "reviews-to-fixes", "what to fix"), ("Keep them", "win-back-churned-customers", "win-back messages")],
  "get-hired": [("Find openings", "find-a-job", "a checked list and a plan"), ("Apply", "tailor-my-application", "resume and letter"), ("Show your work", "portfolio-case-study", "a project story"), ("Decide", "choose-between-job-offers", "a fair comparison"), ("Once you are in", "write-my-self-review", "a self-review and talk notes"), ("Earn more", "ask-for-a-raise", "a case and talk notes")],
  "work-with-data": [("Clean it", "messy-spreadsheet-to-report", "a clean report"), ("Report weekly", "weekly-business-report", "one page each week"), ("Test a change", "ab-test-readout", "a clear verdict"), ("Present it", "data-to-board-deck", "slides")],
  "write-and-publish": [("Plan and film", "idea-to-explainer-video", "a finished video"), ("Cut it down", "long-video-to-shorts", "short clips"), ("Send it out", "weekly-newsletter", "a newsletter issue"), ("Reuse it", "repurpose-one-into-ten", "ten pieces")],
  "study-and-teach": [("Get ready", "study-for-an-exam", "a plan and practice"), ("Gather sources", "review-the-literature", "what is known"), ("Write", "research-paper", "a draft"), ("Teach it", "course-syllabus-and-slides", "a course"), ("Apply for money", "scholarship-or-grant-application", "an application")],
  "design-and-brand": [("Name the look", "brand-kit", "colours and voice"), ("Build a page", "landing-page-from-brief", "a landing page"), ("Improve it", "design-critique-fix-list", "a fix list")],
  "everyday-life": [("Empty the inbox", "clear-my-inbox", "priorities and replies"), ("Plan the week", "plan-my-week", "a weekly plan"), ("Host something", "plan-an-event", "a plan for the day"), ("After meetings", "turn-meetings-into-actions", "who does what"), ("Feed everyone", "plan-weekly-meals", "a menu and shopping list"), ("Get away", "plan-a-trip", "a day-by-day plan"), ("Move", "move-home", "a dated moving plan"), ("Budget", "household-budget", "a monthly plan"), ("Money in order", "receipts-to-expense-sheet", "a sheet for your accountant"), ("Tax time", "get-papers-ready-for-tax", "a paper list and a clean note"), ("Damage at home", "home-insurance-claim", "a claim with proof"), ("Wrong charge", "dispute-a-bill", "a complaint letter"), ("Insurer says no", "appeal-a-health-insurance-denial", "an appeal letter"), ("Help a parent", "care-for-a-parent", "a shared care plan"), ("Stop leaks", "cancel-unused-subscriptions", "a cancel list")],
  "build-software": [("Understand it", "inherit-a-codebase", "a map of the code"), ("Fix", "bug-to-fix-with-tests", "a tested fix"), ("Build", "ship-a-feature", "the feature"), ("Review", "pr-review-and-cleanup", "a clean change"), ("Secure it", "pre-launch-security-check", "a fix list")],
}


def journey(sid, sec_of, built, root):
    """The section as a path: do this, then this. Falls back to nothing when fewer than two steps exist."""
    steps = [x for cat, xs in JOURNEYS.items() if sec_of.get(cat) == sid for x in xs if x[1] in built]
    if len(steps) < 2: return ""
    li = "".join(f'<li><a href="{root}autopilots/{slug}/" title="You get {E(got)}"><span class="jn">{n}</span><b>{E(label)}</b></a></li>' for n, (label, slug, got) in enumerate(steps, 1))
    return (f'<div class="journey" data-hide-search><h4>In order</h4><ol>{li}</ol>'
            '</div>')


def section_get(sid, rs, root):
    n = len(rs)
    names = {s[0]: s[1] for s in SECTIONS}
    parts = [c for c in names if c == sid or any(r.get("category") == c for r in rs)]  # a merged section can hold two runs
    runs = [c for c in parts if os.path.exists(os.path.join(ROOT, "orchestrations", f"{c}-end-to-end", "orchestration.json"))]
    e2e = "".join(f'<a class="btn ghost" href="{root}workflows/{c}-end-to-end/">{E("Run them as one workflow" if len(runs) == 1 else "Run end to end: " + names[c].lower())}</a>' for c in runs)
    return (f'<div class="secget"><a class="btn" data-dl href="{root}downloads/sections/{sid}.zip" download>{I_DL}<span>Download all {n} autopilots</span></a>{e2e}'
            f'<span>One plugin file. In Claude: Plugins, Add, Upload plugin.</span></div>')

def autopilot_install(rc, root):
    uid = "r-" + rc["slug"]
    winps = cmd("irm " + BASE + "/install.ps1 -OutFile install.ps1; .\\install.ps1 -Autopilot " + rc["slug"])
    sh = f"curl -fsSL {BASE}/install.sh | bash -s -- "
    app = (f'<div id="p1-{uid}" role="tabpanel" aria-labelledby="t1-{uid}" class="panel"><h3>Add it to the Claude app</h3>'
           f'<div style="margin:16px 0"><a class="btn" data-dl href="{rc["download_url"]}" download>{I_DL}<span>Download the autopilot (free)</span></a></div>'
           f'<div class="ol"><div>{mock(1, rc["slug"])}<b>1. Download and unzip</b><small>You will see the autopilot ZIP plus one ZIP per skill it uses. Do not unzip those.</small></div>'
           f'<div>{mock(2)}<b>2. Upload each ZIP</b><small>In Claude: Plugins, Add, Upload plugin. Start with the one named autopilot-{E(rc["slug"])}.zip, then autopilot-judge.zip (the checker that confirms the job is really done), then the rest.</small></div>'
           f'<div>{mock(3, "autopilot-" + rc["slug"])}<b>3. Tell Claude the job</b><small>Paste the line below. Claude asks what it needs, runs each step and saves the files.</small></div></div>'
           f'{cmd(rc["first_prompt"])}'
           f'<p class="note">First time? Turn on <b>Code execution and file creation</b> in Settings, Capabilities. '
           f'<a href="https://support.claude.com/en/articles/12512180-use-skills-in-claude">Official guide</a>.</p></div>')
    code = (f'<div id="p2-{uid}" role="tabpanel" aria-labelledby="t2-{uid}" class="panel" hidden><h3>Install it in Claude Code</h3>'
            f'<p>One command installs the autopilot, the independent checker (<code>autopilot-judge</code>) and every skill it needs into <code>~/.claude/skills/</code>, after checking each download.</p>{cmd(sh + "--autopilot " + rc["slug"])}'
            f'<p class="note">On Windows, use PowerShell:</p>{winps}'
            f'<p>Then start Claude Code and say:</p>{cmd(rc["first_prompt"])}</div>')
    tabs = (f'<div class="tabs" role="tablist" aria-label="Install method"><button class="tab" role="tab" id="t1-{uid}" aria-selected="true" aria-controls="p1-{uid}" type="button">Claude app</button>'
            f'<button class="tab" role="tab" id="t2-{uid}" aria-selected="false" tabindex="-1" aria-controls="p2-{uid}" type="button">Claude Code</button></div>')
    return tabs + app + code


SECTIONS = [("start-and-validate", "Start and validate", "Test an idea before you spend time building it."),
            ("launch-and-sell", "Launch and sell", "Get a product out and win your first customers."),
            ("market-and-grow", "Market and grow", "Be found, post steadily and keep people coming back."),
            ("get-hired", "Get hired", "CVs, interviews and the offer."),
            ("work-with-data", "Work with data", "Turn spreadsheets and notes into clear reports."),
            ("write-and-publish", "Write and publish", "Draft, polish and send out writing that sounds like you."),
            ("study-and-teach", "Study and teach", "Research, study guides and lesson plans."),
            ("design-and-brand", "Design and brand", "Look like a real company, then critique and fix."),
            ("build-software", "Build software", "Ship features, fix bugs and understand a codebase."),
            ("everyday-life", "Everyday life", "Plans and comparisons for life outside work."),
            ("ship-mobile-apps", "Ship mobile apps", "Release, check and grow an app."),
            ("run-in-production", "Run in production", "Deploy, speed up, secure and cut costs."),
            ("data-and-ml", "Data and ML", "Clean data, search your documents and train small models."),
            ("law-and-money", "Law and money", "Plain drafts for a professional to review, never advice."),
            ("science-and-research", "Science and research", "Find, compare and cite real papers."),
            ("build-games-and-robots", "Build games and robots", "Prototypes you can run, tested in simulation first.")]


STAGES = [("start", "Start and grow a business", ["start-and-validate", "launch-and-sell", "market-and-grow"]),
          ("build", "Build a product", ["build-software", "run-in-production", "design-and-brand"]),
          ("career", "Your career and study", ["get-hired", "study-and-teach"]),
          ("work", "Everyday life and work", ["everyday-life", "work-with-data", "write-and-publish", "data-and-ml"])]

def count(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def area_picker(secs):
    """Step 1 of the browse page: the areas, grouped by what a person is trying to do. A section missing from STAGES joins the last group."""
    by = {sid: (title, helptxt, rs) for sid, title, helptxt, rs in secs}
    placed = {x for _, _, ids in STAGES for x in ids}
    out = ""
    for key, label, ids in STAGES:
        ids = [x for x in ids if x in by] + ([x for x in by if x not in placed] if key == STAGES[-1][0] else [])
        cards = "".join(f'<a class="area" href="#s-{x}"><b>{E(by[x][0])}</b><small>{E(by[x][1].split(". ")[0].rstrip("."))}</small><span>{count(len(by[x][2]), "job")}</span></a>' for x in ids)
        out += f'<div class="ag ag-{key}"><h3>{label}</h3><div>{cards}</div></div>'
    return f'<div class="areas" data-hide-search><h2>What are you working on?</h2>{out}</div>'


def plan_sections(autopilots):
    """Sections with fewer than 3 autopilots merge into their larger neighbour. Returns [(id, title, help, [autopilots])] and a category->section map."""
    ids = [s[0] for s in SECTIONS]; info = {s[0]: s for s in SECTIONS}
    cnt = {i: sum(1 for r in autopilots if r.get("category") == i) for i in ids}
    target = {i: i for i in ids}
    pref = {"ship-mobile-apps": "build-software", "get-hired": "study-and-teach", "everyday-life": "study-and-teach", "design-and-brand": "write-and-publish"}
    keep = set(pref.values())
    for k, sid in enumerate(ids):
        if 0 < cnt[sid] < 3 and sid not in keep:
            if sid in pref and cnt.get(pref[sid], 0) > 0: target[sid] = pref[sid]; continue
            c = [ids[j] for j in (k + 1, k - 1) if 0 <= j < len(ids) and cnt[ids[j]] > 0]
            if c: target[sid] = max(c, key=lambda x: cnt[x])
    for _ in range(3):
        target = {k: target[v] for k, v in target.items()}
    groups = {}
    for sid in ids:
        if cnt[sid]: groups.setdefault(target[sid], []).append(sid)
    out = []
    for sid in ids:
        if sid not in groups: continue
        parts = sorted(groups[sid], key=ids.index)
        # three or more merged names would fill the left menu, so they share one short label
        title = "Specialist fields" if len(parts) > 2 else info[parts[0]][1] + "".join(", " + info[p][1][0].lower() + info[p][1][1:] for p in parts[1:])
        helptxt = " ".join(info[p][2] for p in parts)
        if len(parts) > 2:  # the short label says nothing about what is inside, so the help line does
            names = [info[p][1] if p == parts[0] else info[p][1][0].lower() + info[p][1][1:] for p in parts]
            helptxt = ", ".join(names[:-1]) + " and " + names[-1] + "."
        out.append((sid, title, helptxt, [r for r in autopilots if target.get(r.get("category")) == sid]))
    return out, target


def is_new(rc, today):
    try: return (dt.date.fromisoformat(today) - dt.date.fromisoformat(rc.get("added", "2000-01-01"))).days <= 1
    except Exception: return False


def popular(autopilots):
    """Autopilots with the most downloads in the last 7 days, from data/usage.csv. Empty until there is enough data."""
    import csv
    p = os.path.join(ROOT, "data", "usage.csv")
    if not os.path.exists(p): return []
    rows = list(csv.DictReader(open(p)))
    dates = sorted({r["date"] for r in rows})
    if len(dates) < 2: return []
    last = dates[-1]; base = next((d for d in dates if (dt.date.fromisoformat(last) - dt.date.fromisoformat(d)).days <= 7), dates[0])
    cur = {r["asset"]: int(r["downloads"]) for r in rows if r["date"] == last}; old = {r["asset"]: int(r["downloads"]) for r in rows if r["date"] == base}
    score = {rc["slug"]: cur.get(rc["slug"] + ".zip", 0) - old.get(rc["slug"] + ".zip", 0) for rc in autopilots}
    top = sorted((s for s in autopilots if score[s["slug"]] > 0), key=lambda s: -score[s["slug"]])[:4]
    return top if sum(score[s["slug"]] for s in top) >= 5 else []


def mini(rc, root=""):
    return (f'<a class="mini" href="{root}autopilots/{rc["slug"]}/"><span class="aud" data-aud="{E(rc["audience"])}">{E(rc["audience"])}</span>'
            f'<b>{E(rc["title"])}</b><small>{E(rc["one_liner"])}</small></a>')


def path_card(pt, built, flows_by_slug, root=""):
    items = "".join(f'<li><label><input type="checkbox" data-r="{x}" aria-label="Done: {E(built[x]["title"])}"><a href="{root}autopilots/{x}/">{E(built[x]["title"])}</a></label></li>' for x in pt["autopilots"])
    wf = flows_by_slug.get(pt.get("workflow", ""))
    wf_h = f'<p class="note">Want this run for you, with saved progress? Use the <a href="{root}workflows/{wf["slug"]}/">{E(wf["title"])}</a> workflow.</p>' if wf else ""
    return (f'<article class="pathc" data-path="{E(pt["slug"])}" data-t="{E((pt["title"] + " " + pt["goal"]).lower())}"><h3>{E(pt["title"])}</h3><p>{E(pt["goal"])}</p>'
            f'<ol class="pline">{items}</ol><p class="rmeta"><span>{len(pt["autopilots"])} autopilots</span><span>{E(pt["total_time"])}</span><span class="pprog"></span></p>{wf_h}</article>')


def flow_install(f, root):
    uid = "f-" + f["slug"]
    sh = f"curl -fsSL {BASE}/install.sh | bash -s -- "
    winps = cmd("irm " + BASE + "/install.ps1 -OutFile install.ps1; .\\install.ps1 -Flow " + f["slug"])
    app = (f'<div id="p1-{uid}" role="tabpanel" aria-labelledby="t1-{uid}" class="panel"><h3>Add it to the Claude app</h3>'
           f'<div style="margin:16px 0"><a class="btn" data-dl href="{f["download_url"]}" download>{I_DL}<span>Download the workflow (free)</span></a></div>'
           f'<div class="ol"><div>{mock(1, f["slug"] + "-workflow")}<b>1. Download and unzip</b><small>You will see the workflow ZIP, one ZIP per autopilot and one per skill. Do not unzip those.</small></div>'
           f'<div>{mock(2)}<b>2. Upload each ZIP</b><small>In Claude: Plugins, Add, Upload plugin. Start with flow-{E(f["slug"])}.zip, then the autopilot-... ones (including autopilot-judge.zip, the checker), then the rest.</small></div>'
           f'<div>{mock(3, "flow-" + f["slug"])}<b>3. Tell Claude the goal</b><small>Paste the line below. Claude shows the map, asks what it needs and saves progress in a STATE.md file.</small></div></div>'
           f'{cmd(f["first_prompt"])}<p class="note">First time? Turn on <b>Code execution and file creation</b> in Settings, Capabilities. '
           f'<a href="https://support.claude.com/en/articles/12512180-use-skills-in-claude">Official guide</a>.</p></div>')
    code = (f'<div id="p2-{uid}" role="tabpanel" aria-labelledby="t2-{uid}" class="panel" hidden><h3>Install it in Claude Code</h3>'
            f'<p>One command installs the workflow, its autopilots and every skill into <code>~/.claude/skills/</code>, after checking each download.</p>{cmd(sh + "--flow " + f["slug"])}'
            f'<p class="note">On Windows, use PowerShell:</p>{winps}<p>Then start Claude Code and say:</p>{cmd(f["first_prompt"])}'
            f'<p class="note">Come back any day and say it again: it reads its STATE.md and picks up where you stopped.</p></div>')
    tabs = (f'<div class="tabs" role="tablist" aria-label="Install method"><button class="tab" role="tab" id="t1-{uid}" aria-selected="true" aria-controls="p1-{uid}" type="button">Claude app</button>'
            f'<button class="tab" role="tab" id="t2-{uid}" aria-selected="false" tabindex="-1" aria-controls="p2-{uid}" type="button">Claude Code</button></div>')
    return tabs + app + code


GATE_KEY = '<p class="note"><span class="gk" aria-hidden="true">◇</span> You decide before it goes on.</p>'


def timeline(f):
    dots = "".join(f'<li class="{"rep" if s.get("repeat") else ""}{" gt" if s.get("gate") else ""}"><i></i><span>{E(s["title"])}</span></li>' for s in f["stages"])
    return f'<ol class="tl" aria-label="Stages">{dots}</ol>'


def nice(name):
    return str(name).replace("-", " ").replace("_", " ").capitalize()


def node(kind, icon, title, body=""):
    return f'<li class="fn {kind}"><span class="fi" aria-hidden="true">{icon}</span><div class="fb"><b>{title}</b>{body}</div></li>'


def chips(items, kind=""):
    return f'<p class="fchips {kind}">' + "".join(f"<span>{E(x)}</span>" for x in items) + "</p>" if items else ""


FI = {"you": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
      "step": '<path d="M5 12h14M13 6l6 6-6 6"/>', "stop": '<path d="M9 5v14M15 5v14"/>',
      "judge": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM8.5 12l2.5 2.5 4.5-5"/>',
      "done": '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 14l2 2 4-4"/>'}


def autopilot_flow(rc, root, by_name):
    """The autopilot as a picture: what you give, each step, where it stops, the judge, what you get."""
    need = [nice(i["name"]) for i in rc["inputs"] if i.get("required")]
    extra = len(rc["inputs"]) - len(need)
    out = node("you", svg(FI["you"]), "You answer a few questions", chips(need) + (f'<small>plus {extra} optional</small>' if extra else ""))
    for n, st in enumerate((s for s in rc["steps"] if s["skill"] in by_name), 1):
        link = f'<a class="fskill" href="{root}skills/{by_name[st["skill"]]["slug"]}/">{E(st["skill"])}</a>'
        out += node("work", str(n), E(nice(st["id"])),
                    f'{link}{chips([st["produces"]], "file")}<details><summary>What it does</summary><p>{E(st["goal"])}</p></details>{SP.step_model(st)}')
        if st["checkpoint"]:
            out += node("stop", svg(FI["stop"]), "It stops. You say yes or ask for changes.")
    checks = "".join(f'<li>{E(c["check"])}</li>' for c in rc.get("done_when", []))
    out += node("judge", svg(FI["judge"]), f"A separate judge checks {len(rc.get('done_when', []))} things",
                f'<small class="loop">&#8635; A failed check sends that step back, up to 2 retries</small><details><summary>See the checks</summary><ul>{checks}</ul></details>')
    out += node("done", svg(FI["done"]), "You get your files", chips(rc["outputs"], "file"))
    return f'<ol class="flow" aria-label="How this autopilot runs">{out}</ol>'


def skill_next(r, in_autopilots, root):
    """How using one skill goes, and where to go after it."""
    how = (node("you", "1", "Add it to Claude", "<small>Use the buttons above. Once is enough.</small>")
           + node("you", "2", "Ask in your own words", "<small>Or copy the line under \u201cTry this in Claude\u201d.</small>")
           + node("work", "3", "Claude follows the skill", "<small>It may ask you a few questions first.</small>")
           + node("done", "4", "You check the result", f"<small>You get: {E(r['c']['you_get'])}</small>"))
    using = in_autopilots.get(r["name"], [])
    if using:
        rc = using[0]
        nxt = (f'<p>This is one step of a bigger job. <a href="{root}autopilots/{rc["slug"]}/"><b>{E(rc["title"])}</b></a> '
               f'runs all {len(rc["steps"])} steps for you and tells you what to do after.</p>')
    else:
        nxt = f'<p>Read the result and ask Claude for changes. For a whole job from start to finish, <a href="{root}browse.html#autopilots">pick a ready-made job</a>.</p>'
    return (f'<h2 style="font-size:1.7rem">How it works</h2><ol class="flow" aria-label="How to use this skill">{how}</ol>'
            f'<h2 style="font-size:1.7rem">What to do next</h2>{nxt}')


def mini_flow(rc):
    """The whole run on one line, for the top of the page."""
    items = ["<li>You answer</li>"]
    items += [f'<li class="{"stop" if s["checkpoint"] else ""}">{E(nice(s["id"]))}</li>' for s in rc["steps"]]
    items += ['<li class="ok">Judge checks</li>', '<li class="ok">Your files</li>']
    stop = '<span class="mkey">&#10074;&#10074; waits for your yes</span>' if any(s["checkpoint"] for s in rc["steps"]) else ""
    return f'<div class="mflow"><ol aria-label="The run at a glance">{"".join(items)}</ol>{stop}<a href="#how">See each step &darr;</a></div>'


def for_you_section(autopilots):
    """Who this is for, in everyday words, and the three things you do."""
    by = {r["slug"]: r for r in autopilots}
    cards = "".join(f'<a class="who" href="autopilots/{s}/"><span>{who}</span><b>&ldquo;{E(want)}&rdquo;</b><small>You get: {E(get)}</small></a>' for s, who, want, get in (
        ("find-a-job", "Looking for a job", "Help me find work and apply", "where to search, openings checked and a weekly plan"),
        ("win-a-client", "Freelancer", "I need to win this client", "a price, an offer and a proposal"),
        ("content-week", "Creator or shop owner", "I need a week of posts", "an article, social posts and a plan"),
        ("course-syllabus-and-slides", "Teacher", "I have to teach this topic", "a course outline and lesson slides"),
        ("research-paper", "Student or researcher", "I am writing a paper", "sources, a review and a better draft"),
        ("plan-my-week", "Anyone", "My to-do list is too long", "a realistic plan for one week")) if s in by)
    steps = "".join(f'<li><b>{h}</b>{p}</li>' for h, p in (
        ("Copy", "Open a job and press Copy."), ("Paste", "Paste it into Claude or another AI that can open links."),
        ("Answer", "It asks you simple questions, then saves your files.")))
    return ('<section id="for-you" class="tight"><div class="wrap"><p class="eyebrow">Is this for me?</p><h2>If you can describe your job, yes.</h2>'
            f'<div class="whos">{cards}</div><ol class="how3">{steps}</ol></div></section>')


def different_section():
    """Why an autopilot is not just another prompt, as two pictures side by side."""
    x = svg('<path d="M7 7l10 10M17 7L7 17"/>')
    plain = (node("off", svg(FI["you"]), "You write a prompt", "<small>You have to know what to ask.</small>")
             + node("off", svg(FI["step"]), "One long answer", "<small>Missing facts can get filled with guesses.</small>")
             + node("off", x, "You check it yourself", "<small>And start again next time.</small>"))
    auto = (node("you", svg(FI["you"]), "It asks you", "<small>Plain questions. You do not write a prompt.</small>")
            + node("work", "1", "It works step by step", "<small>A tested skill for each step, each saving a file.</small>")
            + node("stop", svg(FI["stop"]), "It stops for your yes", "<small>At the decisions that are yours.</small>")
            + node("judge", svg(FI["judge"]), "A judge checks the files", "<small>&#8635; What fails is redone, up to 2 retries.</small>")
            + node("done", svg(FI["done"]), "You keep the files", "<small>And it can learn how you like to work.</small>"))
    return ('<section id="different" class="tight"><div class="wrap"><p class="eyebrow">Why it is different</p><h2>A prompt gives you an answer. An autopilot checks the job got done.</h2>'
            f'<div class="vs"><div><h3>A plain AI chat</h3><ol class="flow">{plain}</ol></div><div class="win"><h3>An autopilot</h3><ol class="flow">{auto}</ol></div></div></div></section>')


def flow_card(f, root=""):
    text = " ".join([f["title"], f["one_liner"], f["audience"], " ".join(f["autopilots"]), " ".join(s["title"] for s in f["stages"])]).lower()
    return (f'<article class="rc fc" data-t="{E(text)}"><span class="aud" data-aud="{E(f["audience"])}">{E(f["audience"])}</span><h3><a href="{root}workflows/{f["slug"]}/">{E(f["title"])}</a></h3><p>{E(f["one_liner"])}</p>'
            f'{timeline(f)}<div class="rmeta"><span>{count(len(f["stages"]), "stage")}</span><span>{count(len(f["autopilots"]), "autopilot")}</span><span>{E(f["duration"])}</span></div>'
            f'<a class="btn" href="{root}workflows/{f["slug"]}/#get">Get this workflow</a></article>')


HEALTH = {}  # slug -> counts, from data/autopilots_health.json (only reports people filed; empty if the file is missing)


def better_with(slug):
    """'Stripe' when at least 5 reported runs both with and without that connection show it helps; else ''."""
    by = (HEALTH.get(slug) or {}).get("by_connection") or {}
    best = ("", 0.0)
    for cid, v in by.items():
        w, o = v["with"], v["without"]
        if w["runs"] >= 5 and o["runs"] >= 5:
            gain = w["passes"] / w["runs"] - o["passes"] / o["runs"]
            if gain > best[1]: best = (cid, gain)
    return best[0]


def chips_line(rc):
    cs = rc.get("connections") or []
    if not cs: return ""
    chips = "".join(f'<li{" class=need" if c["required"] else ""}>{"needs " if c["required"] else ""}{E(c["name"])}</li>' for c in cs)
    return f'<div class="with"><span class="lbl">Works best with</span><ul class="conns">{chips}</ul></div>'


RUNTIME_COLS = [("claude_ai", "Claude"), ("claude_code", "Claude Code"), ("codex", "Codex"), ("gemini_cli", "Gemini CLI"), ("chatgpt", "ChatGPT")]


def connect_table(rc):
    cs = rc.get("connections") or []
    if not cs: return ""
    rows = "".join(
        f'<tr><th scope="row">{E(c["name"])}{" (needed)" if c["required"] else ""}</th><td>{E(c["unlocks"])}</td>'
        + "<td><ul>" + "".join(f'<li><b>{n}:</b> {E(c["how_to_connect"][k] or "Not available; the fallback is used.")}</li>' for k, n in RUNTIME_COLS) + "</ul></td>"
        + f'<td>{E(c["without_it"])}</td><td>{E(c["privacy"])}{" Writes: " + E("; ".join(c["writes"])) + "." if c.get("writes") else ""}</td></tr>' for c in cs)
    return ('<h2 style="font-size:1.7rem;margin-top:36px">Connect for better results</h2><p class="note">All optional. The autopilot asks once, and works without them if you say skip. Google replaced Gemini CLI with Antigravity CLI for free, Google AI Pro and Ultra users on 18 June 2026; Gemini Code Assist Standard or Enterprise licences and paid API keys still have Gemini CLI.</p>'
            '<div class="tablewrap" tabindex="0"><table class="conntable"><thead><tr><th scope="col">Connection</th><th scope="col">What it unlocks</th><th scope="col">How to connect</th>'
            f'<th scope="col">Without it</th><th scope="col">What it reads</th></tr></thead><tbody>{rows}</tbody></table></div>')


def health_line(slug):
    """'Works X of Y reported runs' from the reports people filed, or an honest 'No reports yet'. Nothing is collected silently."""
    h = HEALTH.get(slug) or {}
    y = h.get("reported_runs", 0)
    if not y: return '<p class="health none" title="Only runs people report as GitHub issues are counted. Nothing is collected silently.">No reports yet</p>'
    return f'<p class="health" title="Only runs people report as GitHub issues are counted. Nothing is collected silently.">Works {h.get("passes", 0)} of {y} reported run{"" if y == 1 else "s"}{" · better with " + E(better_with(slug).replace("-", " ").title()) if better_with(slug) else ""}</p>'


PROMPTS = {}   # slug -> the text "Copy" puts on the clipboard, filled by main() before any page is written
RAW = REPO.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/"

def portable_prompt(rc):
    """A prompt that works in any assistant with nothing installed: it points at the autopilot and its skills on GitHub."""
    def skill_url(n):
        hit = sorted(glob.glob(os.path.join(ROOT, "skills", "*", n, "SKILL.md")))
        assert hit, f"no SKILL.md for skill {n} (autopilot {rc['slug']})"
        return RAW + os.path.relpath(hit[0], ROOT).replace(os.sep, "/")
    names = list(dict.fromkeys(st["skill"] for st in rc["steps"]))
    job = re.sub(r"^Run the [^.]*? autopilot\.\s*", "", rc["first_prompt"])
    return "\n".join([f'Run the skillworld autopilot "{rc["title"]}".', "",
        "1. Open this file and follow its steps in order:", RAW + f"autopilots/{rc['slug']}/SKILL.md", "",
        "2. It names these skills. If one is not installed for you, open it here and follow it:"]
        + [f"- {n}: {skill_url(n)}" for n in names]
        + [f"- autopilot-connect: {RAW}autopilots/_connect/SKILL.md", f"- autopilot-judge (final check): {RAW}autopilots/_judge/SKILL.md", "",
           "Files a skill mentions sit next to its SKILL.md. If you cannot open links, say so and I will paste the files.", "", job])

def start_line(slug, label=None):
    """Shows the short name; "Copy" gives the full prompt with GitHub links, so it works without installing."""
    t = f"/autopilot {slug}"
    return (f'<div class="cmd sm"><code>{E(t)}</code><button type="button" data-copy="{E(PROMPTS.get(slug, t))}" aria-label="Copy the prompt for {E(t)}">{I_COPY}<span>Copy</span></button></div>')


LEARNS = "Can learn your way of working"
# The "Make it yours" example: one skill ship-a-feature uses, and three habits. The result is produced by native/merge.py at build time.
EXAMPLE_SKILL = os.path.join("skills", "engineering", "test-driven-development", "SKILL.md")
EXAMPLE_OVERLAY = """<!-- native:change id=pkg-manager op=replace rule=uses-pnpm -->
**Replace** `npm test` → `pnpm test`

<!-- native:change id=rerun-tests op=add-after anchor="## Verification Checklist" rule=always-reruns-tests -->
**Add after "## Verification Checklist"**: Before you say the work is done, run the full test suite one more time and show the result.

<!-- native:change id=pr-first op=note rule=pr-not-push -->
**Note**: Open a pull request. Do not push to main.
"""


def native_example():
    """What really changes: the diff between the catalogue SKILL.md and native/merge.py's output. '' if the skill moved on."""
    path = os.path.join(ROOT, EXAMPLE_SKILL)
    if not os.path.exists(path): return ""
    sys.path.insert(0, os.path.join(ROOT, "native")); sys.dont_write_bytecode = True
    import merge
    up = open(path, encoding="utf-8").read()
    new, conflicts = merge.merge(up, EXAMPLE_OVERLAY, "test-driven-development", hashlib.sha256(up.encode()).hexdigest())
    if conflicts: return ""
    rows = []
    for line in list(difflib.unified_diff(up.splitlines(), new.splitlines(), n=0, lineterm=""))[2:]:
        if line.startswith("@@"): rows.append('<span class="gap">⋯</span>')
        elif line[1:].strip(): rows.append(f'<span class="{"add" if line[0] == "+" else "del"}">{E(line[0] + " " + line[1:])}</span>')
    return "".join(rows)


def yours_section():
    ex = native_example()
    example = ('<h3 class="exh">A real before and after</h3><p class="note">Ship a feature, for someone who uses pnpm, opens pull requests and always re-runs the tests. '
               'This is one of its skills, test-driven-development: lines marked − are the catalogue version, lines marked + are yours.</p>'
               f'<pre class="diff" tabindex="0" aria-label="What changes in the skill">{ex}</pre>'
               '<p class="note">The catalogue copy is kept next to yours, and <code>skillworld native revert test-driven-development</code> puts it back.</p>') if ex else ""
    steps = "".join(f'<div class="step"><h3>{h}</h3><p>{p}</p></div>' for h, p in (
        ("It notices how you work", "Observe: it reads your corrections in Claude Code, your autopilot run files and your project files. A habit counts only after you showed it 3 times."),
        ("It rewrites your skills, you approve", "Tailor: the AI proposes small changes to your installed skills and autopilots. A judge compares old and new, and you say yes or no to each."),
        ("It keeps them fitted", "A daily autopilot brings in catalogue updates and re-applies your changes. Run it yourself, or schedule it if you say yes.")))
    return ('<section id="yours"><div class="wrap"><details class="fold"><summary>Make it yours: skills that learn how you work</summary><p class="eyebrow">Make it yours</p><h2>Skills that learn how you work.</h2>'
            '<p class="lead"><b>Runs only on your computer. Nothing is uploaded. Every change is shown to you first. One command undoes it.</b></p>'
            '<p class="note">The rewriting is done by the AI you already use, and the only download is the public skillworld catalogue.</p>'
            f'<div class="steps">{steps}</div>{example}<p>Install it (Claude Code):</p>{cmd("curl -fsSL " + BASE + "/install.sh | bash -s -- --native")}'
            f'<p class="note">Then run <code>skillworld native init</code>. <a href="{REPO}/blob/main/INSTALL.md#make-your-skills-native">All the commands</a> · '
            f'<a href="{REPO}/blob/main/docs/PLATFORMS.md#native-skills-what-works-where">What works where</a></p></details></div></section>')


def autopilot_card(rc, root="", dup=False, today=""):
    """One card: title, what you get, skills used (in order), the honest health line and the copy-paste start line."""
    used = list(dict.fromkeys(s["skill"] for s in rc["steps"]))
    chain = "".join(f'<li>{E(n)}</li>' for n in used[:3]) + (f'<li class="morek">+{len(used) - 3} more</li>' if len(used) > 3 else "")
    outs = ", ".join(rc["outputs"][:5]) + (f" and {len(rc['outputs']) - 5} more" if len(rc["outputs"]) > 5 else "")
    text = " ".join([rc["title"], rc["one_liner"], rc["audience"], " ".join(rc["skills"]), " ".join(rc["outputs"])]).lower()
    newb = '<span class="newb">New</span>' if today and is_new(rc, today) else ""
    return (f'<article class="rc row" data-t="{E(text)}"{" data-dup=1" if dup else ""}><h3><a href="{root}autopilots/{rc["slug"]}/">{E(rc["title"])}</a>{newb}</h3><p class="one">{E(rc["one_liner"])}</p>'
            f'<span class="when">{E(rc["time_estimate"])}</span>'
            f'{start_line(rc["slug"])}'
            f'<details class="peek"><summary>What you get</summary><div><p class="gets"><b>You get:</b> {E(outs)}</p>'
            f'{chips_line(rc)}'
            f'<div class="used"><span class="lbl">Skills used</span><ul class="chain" aria-label="Skills used, in order">{chain}</ul></div>'
            f'<div class="rmeta"><span>For {E(rc["audience"])}</span><span>{len(rc["steps"])} steps</span><span>Free</span></div>{health_line(rc["slug"])}'
            f'<p class="learns">{LEARNS}</p>'
            f'<a href="{root}autopilots/{rc["slug"]}/#get">Get this autopilot</a></div></details></article>')


def health_text(slug):
    h = HEALTH.get(slug) or {}
    y = h.get("reported_runs", 0)
    return "No reports yet" if not y else f"Works {h.get('passes', 0)} of {y} reported run{'' if y == 1 else 's'}"


def readme_blocks(autopilots, secs, paths, flows):
    """Markdown for the three generated blocks in README.md (autopilots by section, paths, workflows)."""
    cell = lambda t: str(t).replace("|", "/").replace("\n", " ")
    ap_url = lambda slug: BASE + "/autopilots/" + slug + "/"
    out, parts = {}, []
    for sid, title, helptxt, rs in secs:
        rows = []
        for r in rs:
            skills = ", ".join(dict.fromkeys(st["skill"] for st in r["steps"]))
            rows.append("| [" + cell(r["title"]) + "](" + ap_url(r["slug"]) + ") | " + cell(r["audience"]) + " | " + cell(r["one_liner"]) + " | " + cell(skills)
                        + " | `/autopilot " + r["slug"] + "` | " + health_text(r["slug"]) + " |")
        parts.append("### " + title + "\n\n" + helptxt + "\n\n| Autopilot | For | What you get | Skills used | Start line | Reports |\n|---|---|---|---|---|---|\n" + "\n".join(rows))
    out["autopilots"] = "\n\n".join(parts)
    built = {r["slug"] for r in autopilots}
    out["paths"] = "\n".join("- **" + cell(pt["title"]) + "** (about " + cell(pt["total_time"]) + "): " + " → ".join("[" + a + "](" + ap_url(a) + ")" for a in pt["autopilots"] if a in built) for pt in paths)
    out["workflows"] = "| Workflow | For | What it does | Claude Code |\n|---|---|---|---|\n" + "\n".join(
        "| [" + cell(f["title"]) + "](" + BASE + "/workflows/" + f["slug"] + "/) | " + cell(f["audience"]) + " | " + cell(f["one_liner"]) + " | `" + f["slug"] + "` |" for f in flows)
    return out


def update_readme(blocks):
    """Fill the <!-- BEGIN x --> ... <!-- END x --> blocks in README.md and docs/README.head.md (the daily evaluate.py copies the head into README.md)."""
    for rel in ("README.md", os.path.join("docs", "README.head.md")):
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path): continue
        txt = open(path, encoding="utf-8").read(); new = txt
        for name, body in blocks.items():
            new = re.sub(rf"(<!-- BEGIN {name} -->\n).*?(\n?<!-- END {name} -->)", lambda m: m.group(1) + body + "\n" + m.group(2).lstrip("\n"), new, flags=re.S)
        if new != txt: open(path, "w", encoding="utf-8").write(new)


def main():
    global FOOT, N_SKILLS
    titles = vertical_titles()
    cards = {c["name"]: c for c in J("data/cards.json")}
    dls = {d["folder"]: d for d in J("data/downloads.json")}
    summary = J("data/summary.json")
    allsk = J("data/skills.json")
    curation = J("curation.json")
    meta = {m["repo"]: m for m in J("data/repo-meta.json")}
    packs = J("data/packs.json") if os.path.exists(os.path.join(ROOT, "data/packs.json")) else []
    autopilots = J("data/autopilots.json") if os.path.exists(os.path.join(ROOT, "data/autopilots.json")) else []
    try: HEALTH.update(J("data/autopilots_health.json").get("autopilots", {}))
    except (OSError, ValueError): pass
    flows = J("data/orchestrations.json") if os.path.exists(os.path.join(ROOT, "data/orchestrations.json")) else []
    today = summary["updated"][:10]; N_SKILLS = summary["winners"]
    FOOT = f"Updated {today} · {summary['skills']:,} skills scored from {summary['repos']} repos"
    changelog = load_changelog()

    win = [s for s in allsk if s["status"] == "winner"]
    by_v = {}
    for s in win: by_v.setdefault(s["vertical"], []).append(s)

    # --- build-time safety assertions ---
    ex = curation.get("exclude", {})
    excl = list(ex.keys()) if isinstance(ex, dict) else list(ex)
    for s in win:
        assert not s.get("excluded"), f"excluded skill in final set: {s['id']}"
        assert not any(fnmatch.fnmatch(s["id"], p) or fnmatch.fnmatch(f"{s['repo']}::{s['name']}", p) for p in excl), f"curation-excluded skill in final set: {s['id']}"
        assert s["vertical"] not in FORBIDDEN_VERTICALS, f"forbidden vertical: {s['id']}"
        assert not FORBIDDEN_WORDS.search(s["name"] + " " + s["description"]), f"suspicious skill in final set: {s['id']}"

    # --- first-seen dates (seeded from CHANGELOG once, then kept in data/first_seen.json) ---
    fs_path = os.path.join(ROOT, "data", "first_seen.json")
    seen = json.load(open(fs_path)) if os.path.exists(fs_path) else None
    if seen is None:
        seen = {s["local_path"]: "" for s in win}
        idx = {f"{s['repo']}::{s['name']}": s for s in win}
        for head, items in reversed(changelog):
            for it in items:
                m = re.search(r"entered final set: `([^`]+)`", it)
                if m and m.group(1) in idx and not seen[idx[m.group(1)]["local_path"]]:
                    seen[idx[m.group(1)]["local_path"]] = head[:10]
    for s in win: seen.setdefault(s["local_path"], today)
    live = {s["local_path"] for s in win}
    seen = {k: v for k, v in seen.items() if k in live}
    json.dump(seen, open(fs_path, "w"), indent=0, sort_keys=True)
    tdate = dt.date.fromisoformat(today)
    skill_new = lambda p: bool(seen.get(p)) and 0 <= (tdate - dt.date.fromisoformat(seen[p])).days <= 7

    # --- assemble records ---
    win.sort(key=lambda s: -s["score"])
    slugs, recs = set(), []
    for s in win:
        d = dls.get(s["local_path"]); c = cards[s["name"]]
        slug = (d or {}).get("zip_name") or s["name"]
        if slug in slugs: slug = f"{slug}--{s['repo'].split('/')[0].lower()}"
        slugs.add(slug)
        zipf = os.path.join(ROOT, d["zip_file"]) if d and d.get("zip_file") and os.path.exists(os.path.join(ROOT, d["zip_file"])) else None
        reason = "too large to package" if d and d.get("too_large") else ("; ".join(s["risk_flags"]) if s["risk_flags"] else "it is not packaged")
        recs.append(dict(s=s, c=c, slug=slug, zip=zipf, nozip_reason=reason, name=s["name"], level=c["level"], v=s["vertical"],
                         vtitle=titles.get(s["vertical"], s["vertical"]), folder=f"{REPO}/tree/main/{s['local_path']}",
                         summary=c["one_liner"], rank=s["vertical_rank"], score=s["score"], seen=seen.get(s["local_path"], ""), new=skill_new(s["local_path"])))

    # --- output dirs and static files ---
    shutil.rmtree(SITE, ignore_errors=True)
    for sub in ("downloads/bundles", "downloads/packs", "downloads/autopilots", "downloads/recipes", "downloads/flows", "skills", "autopilots", "recipes", "workflows"): os.makedirs(os.path.join(SITE, sub))
    shutil.copy(os.path.join(SRC, "app.js"), os.path.join(SITE, "app.js"))
    shutil.copy(os.path.join(SRC, "share.jpg"), os.path.join(SITE, "share.jpg"))
    for f in ("start.js", "find.js", "home.js"): shutil.copy(os.path.join(SRC, f), os.path.join(SITE, f))
    os.makedirs(os.path.join(SITE, "data")); shutil.copy(os.path.join(SRC, "platforms.json"), os.path.join(SITE, "data", "platforms.json"))
    open(os.path.join(SITE, "style.css"), "w").write(open(os.path.join(SRC, "fonts.css")).read() + open(os.path.join(SRC, "style.css")).read() + open(os.path.join(SRC, "simple.css")).read() + open(os.path.join(SRC, "plain.css")).read())
    colours = "\n".join(l for l in open(os.path.join(SRC, "style.css")).read().split("\n")[:4] if l.startswith((":root{", "[data-theme=dark]{")))
    open(os.path.join(SITE, "plain.css"), "w").write(open(os.path.join(SRC, "fonts.css")).read() + colours + "\nbody{margin:0}.skip{position:absolute;left:12px;top:-80px;background:var(--ink);color:var(--bg);padding:12px 16px;border-radius:10px;z-index:20}.skip:focus{top:12px}\n" + open(os.path.join(SRC, "plain.css")).read())
    shutil.copytree(os.path.join(SRC, "fonts"), os.path.join(SITE, "fonts"))
    for f in ("install.sh", "install.ps1"):
        open(os.path.join(SITE, f), "w", newline="\n").write(open(os.path.join(SRC, f)).read().replace("__BASE__", BASE))
    open(os.path.join(SITE, ".nojekyll"), "w").write("")
    shutil.copytree(os.path.join(ROOT, "viewer"), os.path.join(SITE, "watch"))

    # --- zips, bundles, checksums ---
    sums = []
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    for r in recs:
        if r["zip"]:
            dst = os.path.join(SITE, "downloads", r["slug"] + ".zip"); shutil.copy(r["zip"], dst)
            sums.append((sha(dst), r["slug"] + ".zip"))
    def make_bundle(key, members, blurb):
        path = os.path.join(SITE, "downloads", "bundles", key + ".zip"); names = set(); n = 0
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for r in members:
                if r["name"] in names: continue
                names.add(r["name"]); n += 1
                with zipfile.ZipFile(r["zip"]) as src:
                    for info in src.infolist(): z.writestr(info, src.read(info.filename))
            z.writestr(zipfile.ZipInfo("START-HERE.txt", (2020, 1, 1, 0, 0, 0)), blurb + "\n\nClaude Code: unzip this into ~/.claude/skills/ (or use the install.sh command on the website).\nClaude app: upload skills one at a time from the website instead; this bundle holds skill folders, not uploadable ZIPs.\nEach skill folder has its own LICENSE and SOURCE.md.\n")
        sums.append((sha(path), f"bundles/{key}.zip")); return n
    zr = [r for r in recs if r["zip"]]
    make_bundle("top-25", [r for r in zr if r["level"] != "engineer"][:25], "skillworld Starter pack: 25 of the best skills anyone can use.")
    bundle_info = []
    for v in VERTICAL_ORDER:
        mem = [r for r in zr if r["v"] == v]
        if mem: bundle_info.append((v, titles.get(v, v), make_bundle(v, mem, f"skillworld bundle: {titles.get(v, v)}.")))
    for pk in packs:
        if pk.get("zip_file") and os.path.exists(os.path.join(ROOT, pk["zip_file"])):
            shutil.copy(os.path.join(ROOT, pk["zip_file"]), os.path.join(SITE, "downloads", "packs", pk["slug"] + ".zip"))
    # The one file for every job (scripts/build_master.py).
    for f in ("skillworld.zip", "skillworld.md"):
        src = os.path.join(ROOT, "dist", "master", f)
        assert os.path.exists(src), f"{f} is missing: run scripts/build_master.py first"
        shutil.copy(src, os.path.join(SITE, "downloads", f))
        if f.endswith(".zip"): sums.append((sha(src), f))
    tsv = []
    # The independent checker every autopilot and workflow installs next to its conductor (skill name autopilot-judge).
    jsrc = os.path.join(ROOT, "dist", "autopilots", "conductors", "autopilot-judge.zip")
    assert os.path.exists(jsrc), "autopilot-judge.zip is missing: run scripts/package.py first"
    jdst = os.path.join(SITE, "downloads", "autopilots", "autopilot-judge.zip"); shutil.copy(jsrc, jdst); sums.append((sha(jdst), "autopilots/autopilot-judge.zip"))
    pdst = os.path.join(SITE, "downloads", "autopilots", "three-colour-palette.zip"); shutil.copy(os.path.join(ROOT, "dist", "autopilots", "conductors", "three-colour-palette.zip"), pdst); sums.append((sha(pdst), "autopilots/three-colour-palette.zip"))
    kdst = os.path.join(SITE, "downloads", "autopilots", "autopilot-connect.zip"); shutil.copy(os.path.join(ROOT, "dist", "autopilots", "conductors", "autopilot-connect.zip"), kdst); sums.append((sha(kdst), "autopilots/autopilot-connect.zip"))
    for rc in autopilots:
        for key, rel in ((rc["zip_file"], f"autopilots/{rc['slug']}.zip"), (rc["conductor_zip"], f"autopilots/autopilot-{rc['slug']}.zip")):
            src = os.path.join(ROOT, key)
            if os.path.exists(src):
                dst = os.path.join(SITE, "downloads", rel); shutil.copy(src, dst); sums.append((sha(dst), rel))
        tsv.append("\t".join([rc["slug"], f"{rc['title']}: {rc['one_liner']}", " ".join(rc["skills"]), rc["first_prompt"]]))
        # Backward compatibility for one release: the old download names (downloads/recipes/...) serve the same files,
        # so installers and links from before the rename keep working.
        for key, rel in ((rc["zip_file"], f"recipes/{rc['slug']}.zip"), (rc["conductor_zip"], f"recipes/recipe-{rc['slug']}.zip")):
            src = os.path.join(ROOT, key)
            if os.path.exists(src):
                dst = os.path.join(SITE, "downloads", rel); shutil.copy(src, dst); sums.append((sha(dst), rel))
    open(os.path.join(SITE, "downloads", "autopilots.tsv"), "w").write("\n".join(tsv) + "\n")
    open(os.path.join(SITE, "downloads", "recipes.tsv"), "w").write("\n".join(tsv) + "\n")   # old name, same list
    _paths = J("data/paths.json") if os.path.exists(os.path.join(ROOT, "data/paths.json")) else []
    stsv = []
    for sid, title, _, rs in plan_sections(autopilots)[0]:
        dst = os.path.join(SITE, "downloads", "sections", sid + ".zip"); section_plugin(dst, sid, title, rs); sums.append((sha(dst), f"sections/{sid}.zip"))
        stsv.append("\t".join([sid, title, " ".join(r["slug"] for r in rs), "Run any autopilot, for example: " + rs[0]["first_prompt"]]))
    open(os.path.join(SITE, "downloads", "sections.tsv"), "w").write("\n".join(stsv) + "\n")
    open(os.path.join(SITE, "downloads", "paths.tsv"), "w").write("\n".join("\t".join([pt["slug"], f"{pt['title']}: {pt['goal']} ({pt['total_time']})", " ".join(pt["autopilots"]), "Run " + pt["autopilots"][0] + " first, then " + ", then ".join(pt["autopilots"][1:])]) for pt in _paths) + "\n")
    ftsv = []
    for f in flows:
        for key, rel in ((f["zip_file"], f"flows/{f['slug']}-workflow.zip"), (f["conductor_zip"], f"flows/flow-{f['slug']}.zip")):
            src = os.path.join(ROOT, key)
            if os.path.exists(src):
                dst = os.path.join(SITE, "downloads", rel); shutil.copy(src, dst); sums.append((sha(dst), rel))
        ftsv.append("\t".join([f["slug"], f"{f['title']}: {f['one_liner']}", " ".join(f["install_items"]), f["first_prompt"]]))
    open(os.path.join(SITE, "downloads", "flows.tsv"), "w").write("\n".join(ftsv) + "\n")
    # Native skills (install.sh --native).
    nsrc = os.path.join(ROOT, "dist", "native.zip")
    assert os.path.exists(nsrc), "native.zip is missing: run scripts/package.py first"
    ndst = os.path.join(SITE, "downloads", "native.zip"); shutil.copy(nsrc, ndst); sums.append((sha(ndst), "native.zip"))
    scz = os.path.join(ROOT, "dist", "scout", "skill-scout.zip")
    if os.path.exists(scz):
        dst = os.path.join(SITE, "downloads", "skill-scout.zip"); shutil.copy(scz, dst); sums.append((sha(dst), "skill-scout.zip"))
    sci = os.path.join(ROOT, "scout", "index", "scout-index.json")
    if os.path.exists(sci): shutil.copy(sci, os.path.join(SITE, "scout-index.json"))
    for ad in ("chatgpt", "gemini"):
        src = os.path.join(ROOT, "scout", "adapters", ad, "instructions.md")
        if os.path.exists(src):
            os.makedirs(os.path.join(SITE, "scout", ad), exist_ok=True); shutil.copy(src, os.path.join(SITE, "scout", ad, "instructions.md"))
    os.makedirs(os.path.join(SITE, "downloads", "simple"))
    for rc in autopilots:
        for ext, src in ((".zip", rc["slug"] + ".zip"), (".txt", "paste.txt")):
            p_ = os.path.join(ROOT, "dist", "portable", rc["slug"], src)
            if ext == ".zip" and not os.path.exists(p_): continue   # a licence does not allow changes
            assert os.path.exists(p_), f"{src} is missing: run scripts/build_portable.py first"
            dst = os.path.join(SITE, "downloads", "simple", rc["slug"] + ext); shutil.copy(p_, dst); sums.append((sha(dst), f"simple/{rc['slug']}{ext}"))
    open(os.path.join(SITE, "downloads", "checksums.txt"), "w").write("".join(f"{h}  {n}\n" for h, n in sorted(sums, key=lambda x: x[1])))

    # --- skills.json for client-side search ---
    sj = [dict(name=r["name"], slug=r["slug"], summary=r["summary"], v=r["v"], vtitle=r["vtitle"], score=r["score"], rank=r["rank"], repo=r["s"]["repo"],
               stars=r["s"]["stars"], lic=r["s"]["license"] or "", pin=bool(r["s"].get("pinned")), seen=r["seen"], who=r["c"]["who_its_for"], new=r["new"], g=V2G.get(r["v"], "dev")) for r in recs]
    json.dump(sj, open(os.path.join(SITE, "skills.json"), "w"), ensure_ascii=False, separators=(",", ":"))

    # --- home page ---
    def card(r):
        s = r["s"]
        ribbon = '<span class="ribbon">New this week</span>' if r["new"] else ""
        return (f'<article class="sk">{ribbon}<h3><a href="skills/{r["slug"]}/">{E(r["name"])}</a></h3><p>{E(r["summary"])}</p>'
                f'<div class="meta"><span class="tag">{E(r["vtitle"])}</span><span class="rank">Score {r["score"]:g}</span>'
                f'<span>{E(s["repo"])} ★ {stars_fmt(s["stars"])}</span><span>{E(s["license"] or "see source")}</span></div>'
                f'<a class="btn ghost" href="skills/{r["slug"]}/#get">Get this skill</a></article>')
    pills = '<button class="pill" type="button" data-g="" aria-pressed="true">All</button>' + "".join(
        f'<button class="pill" type="button" data-g="{g[0]}" data-name="{E(g[1])}" aria-pressed="false">{E(g[1])} <b>{sum(1 for r in recs if r["v"] in g[3])}</b></button>'
        for g in GROUPS if any(r["v"] in g[3] for r in recs))
    nz = sum(1 for r in recs if r["zip"])
    news_h, news_items = changelog[0] if changelog else (today, [])
    grab = lambda it: re.search(r"`([^`]+)`", it).group(1).split("::")[-1]
    entered = [grab(i) for i in news_items if "entered final set" in i and "`" in i]
    left = [grab(i) for i in news_items if ("left" in i or "➖" in i) and "`" in i]
    news = "".join(f"<li>{E(i)}</li>" for i in news_items if "`" not in i)
    if entered: news += f"<li><b>{len(entered)} entered the final set:</b> {E(', '.join(entered[:8]))}{' and %d more' % (len(entered) - 8) if len(entered) > 8 else ''}</li>"
    if left: news += f"<li><b>{len(left)} left:</b> {E(', '.join(left[:8]))}</li>"
    rbars = "".join(f'<div class="bar"><span>{n}</span><i><b style="width:{pct}%"></b></i><span>{pts}</span></div>' for n, pct, pts in
                    [("Instruction quality", 100, "30 pts"), ("Adoption", 83, "25 pts"), ("Spec compliance", 50, "15 pts"), ("Safety", 50, "15 pts"), ("Freshness", 33, "10 pts"), ("Human curation", 17, "5 pts")])
    ico = lambda p: f'<div class="ico">{svg(p)}</div>'
    secs, sec_of = plan_sections(autopilots)
    built = {r["slug"]: r for r in autopilots}
    flows_by_slug = {f["slug"]: f for f in flows}
    paths = J("data/paths.json") if os.path.exists(os.path.join(ROOT, "data/paths.json")) else []
    clash = {s_[0] for s_ in SECTIONS} & set(built)
    assert not clash, f"autopilot slug equals a section id: {clash}"
    rsections = ""
    for sid, title, helptxt, rs in secs:
        cards = ""
        for rc in rs:
            first = sec_of.get(rc.get("category")) == sid
            cards += autopilot_card(rc, "", dup=not first, today=today)
        for rc in autopilots:  # also_in: show in a second section too (hidden duplicates in search)
            if rc not in rs and sec_of.get(rc.get("also_in", [None])[0] if rc.get("also_in") else None) == sid:
                cards += autopilot_card(rc, "", dup=True, today=today)
        rsections += f'<section class="sec" id="s-{sid}"><h3 class="sech"><a href="autopilots/{sid}/">{E(title)}</a><span class="seccount">{len(rs)}</span></h3><p class="sechelp">{E(helptxt)}</p>{journey(sid, sec_of, built, "")}<div class="rgrid">{cards}</div>{section_get(sid, rs, "")}</section>'
    PROMPTS.update({r["slug"]: portable_prompt(r) for r in autopilots})
    feat = [r for r in autopilots if r.get("featured")][:4]
    start_h = (f'<div class="strip" data-hide-search><h3>Start here</h3><p class="note">Four to try first.</p><div class="minis">{"".join(mini(r) for r in feat)}</div></div>' if feat else "")
    pop = popular(autopilots)
    pop_h = (f'<div class="strip" data-hide-search><h3>Popular this week</h3><div class="minis">{"".join(mini(r) for r in pop)}</div></div>' if pop else "")
    paths_h = (f'<div class="strip" id="paths" data-hide-search><h3>Paths: autopilots in order</h3><p class="note">A path is a few autopilots to run one after another toward a bigger goal. Tick them off as you go (saved in this browser only).</p>'
               f'<div class="paths">{"".join(path_card(pt, built, flows_by_slug) for pt in paths)}</div></div>' if paths else "")
    rcards = ""
    fcards = "".join(flow_card(f) for f in flows)
    drift = "".join(f'<span><i></i>{E(o)}</span>' for o in ["pitch-deck.pptx", "launch-plan.md", "board-deck.pptx", "investor-update.pdf", "audit.md", "proposal.docx"][:6])
    chips = "".join(f'<button class="chip" type="button" aria-pressed="false">{E(t)}</button>' for t in ["Launch a product", "Investor update", "Win a client", "SEO audit", "Research paper"])
    home = f'''<section class="hero" id="home"><div class="wrap"><h1>Pick a job. <em>AI does it with you.</em></h1>
<div class="search" role="search">{I_SEARCH}<input id="q" type="search" placeholder="What job do you want done?" aria-label="Search autopilots and skills" autocomplete="off"></div></div></section>
<section id="autopilots" class="tight"><span id="recipes"></span><div class="wrap"><h2 class="vh">Autopilots</h2>
<p class="lead">Press <b>Copy</b> and paste into Claude or another AI that can open links. Nothing to install.</p>
{area_picker(secs)}
<p class="also" id="also" hidden></p>
<div id="rgrid">{rsections}</div>
{paths_h}
<div class="empty" id="rempty" hidden>No ready-made job for that yet. Try a simpler word, or <a href="{REPO}/issues/new?template=request-an-autopilot.yml">request an autopilot</a>.</div>
<div class="after" data-hide-search><p class="note">Missing a job? <a href="{REPO}/issues/new?template=request-an-autopilot.yml">Request an autopilot</a>.</p>{SP.switching_line()}</div></div></section>
<section id="workflows"><div class="wrap"><h2>Running something bigger? Take a whole workflow.</h2>
<p class="lead">An autopilot does one job. A workflow runs the whole system: autopilots and skills in stages, with decisions you make, progress it saves, and a weekly or monthly rhythm where it fits.</p>
<div class="rgrid">{fcards}</div></div></section>
<section id="install"><div class="wrap"><div class="install"><h2>Add an autopilot or a single skill.</h2><p class="lead">You only need this to keep one for next time. To try a job once, open <a href="#autopilots">Jobs</a> and press Start.</p>{install_block(None, packs, bundle_info)}</div></div></section>
<section id="why"><div class="wrap"><details class="fold"><summary>Why autopilots</summary><h2>A skill is a tool. An autopilot is the finished job.</h2>
<p class="lead">Most people do not want a skill. They want the pitch deck, the audit, the proposal. An autopilot is built around that result.</p>
<div class="vs"><div class="vs-a"><h3>Loose skills</h3><ul><li>Hundreds to choose from, and you have to know which</li><li>Each one does a small piece of the job</li><li>You work out the order and what to hand over between them</li><li>Results end up scattered across chats</li><li>You only find a missing step when something breaks</li></ul></div>
<div class="vs-b"><h3>An autopilot</h3><ul><li>You pick the job, not the tools</li><li>Skills chosen and ordered for you</li><li>Handoffs worked out, with checkpoints where you approve</li><li>Everything saved as files in one folder</li><li>A real worked example you can read before you start</li></ul></div></div></details></div></section>
<section id="how"><div class="wrap"><details class="fold"><summary>How autopilots work</summary><h2>Pick one. Connect what you like. A judge checks it.</h2>
<p class="lead">No agent to build and nothing to configure. Claude does the work, a separate checker decides if it is done, and every failure makes the autopilot better.</p>
<div class="steps"><div class="step"><div class="art" aria-hidden="true"><div class="mock-search">{svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', 16)} /autopilot brand-kit<b></b></div></div><h3>Pick one</h3><p>Choose the job, add the autopilot once, then paste its start line. It asks what you can connect (optional), so it uses your real data.</p></div>
<div class="step"><div class="art" aria-hidden="true"><div class="mock-tog">judge <i></i></div></div><h3>It runs, a judge checks it</h3><p>Claude runs the skills in order and saves your files. A separate judge tests every “done when” check with evidence, and reruns what fails.</p></div>
<div class="step"><div class="art" aria-hidden="true"><div class="mock-dl">{svg('<path d="M20 11a8 8 0 00-14-4M4 4v4h4M4 13a8 8 0 0014 4M20 20v-4h-4"/>')}</div></div><h3>Failures make it better</h3><p>If a check still fails, you can send a private-by-default report. Three or more of the same failure open a proposed fix, and the owner approves every change.</p></div></div></details></div></section>
<section id="browse"><div class="wrap"><h2>All {len(recs)} single skills.</h2><p class="lead">Every autopilot is made of these. Add one on its own if you only need a single job done.</p></div></section>
<section id="list" class="tight"><div class="wrap"><h2 class="vh" id="listtitle">All skills</h2>
<div class="pills" id="pills" role="group" aria-label="Category">{pills}</div><div class="pills sub" id="subs" role="group" aria-label="Sub-category" hidden></div>
<div class="count" id="count" aria-live="polite">{len(recs)} skills</div>
<div class="grid" id="grid">{"".join(card(r) for r in recs[:PRERENDER])}</div><div class="morewrap"><button class="btn ghost" id="more" type="button" hidden>Show more</button></div><div class="empty" id="empty" hidden>No skill matches that yet. Try a simpler word, or <a href="{REPO}/issues/new?template=suggest-a-repo.md">suggest a repo</a>.</div></div></section>
{yours_section()}
<section id="scout"><div class="wrap"><details class="fold"><summary>Skill Scout: the right autopilot when you need it</summary><div class="scoutbox"><div><h2>Get the right autopilot, right when you need it.</h2>
<p class="lead">A tiny free skill that notices when you start a big job an autopilot already covers, and offers it once. It never pushes, and it installs only after you say yes.</p>
<div class="cta" style="justify-content:flex-start;margin-top:22px"><a class="btn" data-dl href="downloads/skill-scout.zip" download>{I_DL}<span>Download Skill Scout</span></a></div></div>
<div class="demo" aria-hidden="true"><div class="d-you">Help me put together a pitch deck for my startup.</div><div class="d-tip">Tip: skillworld has a free autopilot for this whole job, <b>Launch a product</b>. Want me to add it? <i>yes / not now / stop suggesting</i></div></div></div>
<div class="tabs" role="tablist" aria-label="Scout setup"><button class="tab" role="tab" id="t1-scout" aria-selected="true" aria-controls="p1-scout" type="button">Claude</button><button class="tab" role="tab" id="t2-scout" aria-selected="false" tabindex="-1" aria-controls="p2-scout" type="button">ChatGPT</button><button class="tab" role="tab" id="t3-scout" aria-selected="false" tabindex="-1" aria-controls="p3-scout" type="button">Gemini</button><button class="tab" role="tab" id="t4-scout" aria-selected="false" tabindex="-1" aria-controls="p4-scout" type="button">Other tools</button></div>
<div id="p1-scout" role="tabpanel" aria-labelledby="t1-scout" class="panel"><h3>Claude app and Claude Code</h3><p><b>Claude Code:</b> one command, and Scout can install what it suggests after your yes.</p>{cmd("curl -fsSL " + BASE + "/install.sh | bash -s -- skill-scout")}<p><b>Claude app:</b> download the ZIP above, then Plugins, Add, Upload plugin. The app cannot install from inside a chat, so Scout gives you the link and the three upload steps.</p></div>
<div id="p2-scout" role="tabpanel" aria-labelledby="t2-scout" class="panel" hidden><h3>ChatGPT</h3><p><b>Work accounts</b> that allow it can upload the ZIP above: Plugins, Skills tab, Add, Upload from your computer. On a <b>personal account</b>, paste <a href="scout/chatgpt/instructions.md">these instructions</a> into a Project instead.</p></div>
<div id="p3-scout" role="tabpanel" aria-labelledby="t3-scout" class="panel" hidden><h3>Gemini</h3><p>Upload the ZIP above on gemini.google.com: Skills, Create, Upload. If your account does not show Skills, paste <a href="scout/gemini/instructions.md">these instructions</a> into a chat. In a terminal, <code>gemini skills install</code> also works where Gemini CLI is still offered; Antigravity CLI users can put skill folders in <code>~/.agents/skills/</code>.</p></div>
<div id="p4-scout" role="tabpanel" aria-labelledby="t4-scout" class="panel" hidden><h3>Codex CLI, Cursor and others</h3><p>Unzip <code>skill-scout</code> into the tool's skills folder, for example <code>~/.agents/skills/</code> or <code>.cursor/skills/</code>. The index it searches is public: <a href="scout-index.json">scout-index.json</a>.</p></div>
</details></div></section>
<section id="how-we-rank"><div class="wrap"><details class="fold"><summary>How we rank</summary><h2>Scored the same way, every day.</h2>
<p class="lead">Every skill gets a score out of 100. We compare skills that do the same job and keep only the best one, so you are not wading through copies.</p>
<div class="two"><div class="panel-box"><h3>What counts</h3><div class="bars">{rbars}</div><p class="note" style="margin-top:16px"><a href="{REPO}/blob/main/METHODOLOGY.md">Read the full method</a>. People review the list too, and can remove or pin skills.</p></div>
<div class="panel-box"><h3>What’s new · {E(news_h)}</h3><ul class="news">{news or "<li>No changes today.</li>"}</ul><p class="note"><a href="{REPO}/blob/main/CHANGELOG.md">See the full changelog</a></p></div></div></details></div></section>'''
    open(os.path.join(SITE, "browse.html"), "w").write(page("Browse everything · skillworld", "Every free autopilot, workflow and skill: ready-made plans that run a whole job from idea to finished files.", home, "", "browse.html"))
    start = HP.home_body(autopilots, flows, summary, PP.groups(autopilots), PP.search_data(autopilots), PP.goal_words)
    bad = SP.plain_words(HP.without_story(start), new=True)
    assert not bad, f"engineer words on the home page: {bad}"
    shown = SP.samples_body()
    bad = SP.plain_words(shown, new=True)
    assert not bad, f"engineer words on /samples/: {bad}"
    os.makedirs(os.path.join(SITE, "samples"))
    for v in J("site_src/videos.json"):
        for ext in ("mp4", "jpg"):
            shutil.copy(os.path.join(ROOT, "docs", "samples", "videos", f'{v["slug"]}.{ext}'), os.path.join(SITE, "samples"))
    open(os.path.join(SITE, "samples", "index.html"), "w").write(page("Sample videos · skillworld", "Short videos made by AI with skillworld, with their pictures and sources.", shown, "../", "samples/", plain=True, scripts=("home.js",)))
    one = SP.get_body()
    bad = SP.plain_words(one.split('<details class="more dev">')[0], new=True)
    assert not bad, f"engineer words on the one-file page: {bad}"
    os.makedirs(os.path.join(SITE, "get"))
    open(os.path.join(SITE, "get", "index.html"), "w").write(page("Get everything in one file · skillworld", "One download for every job: say what you need and your AI gets the right one.", one, "../", "get/", plain=True, dev=True))
    open(os.path.join(SITE, "index.html"), "w").write(page("skillworld: say what you need done", f"Say what you need done. Your AI gets the best way to do it: {len(autopilots)} ready jobs and {len(flows)} bigger goals, free and updated every day.", start, "", "", plain=True, scripts=("find.js", "home.js")))
    for rel, title, desc, html_ in (("jobs", f"All {len(autopilots)} jobs · skillworld", "Every job skillworld can do, by kind of work. Your AI gets the exact steps.", PP.all_jobs_body(autopilots)),
                                    ("goals", f"{len(flows)} bigger goals · skillworld", "Jobs joined in the right order, from the first step to the last. You decide before it goes on.", PP.goals_body(flows)),
                                    ("companies", "By company · skillworld", "Find your kind of company and see its whole line of jobs, in the right order.", PP.companies_body(flows))):
        bad = SP.plain_words(html_, new=True)
        assert not bad, f"engineer words on /{rel}/: {bad}"
        os.makedirs(os.path.join(SITE, rel))
        open(os.path.join(SITE, rel, "index.html"), "w").write(page(title, desc, html_, "../", rel + "/", plain=True, scripts=("home.js",)))

    in_autopilots = {}
    for rc in autopilots:
        for n in rc["skills"]: in_autopilots.setdefault(n, []).append(rc)
    # --- skill pages ---
    parts = [("Adoption", "adoption", 25), ("Freshness", "freshness", 10), ("Spec compliance", "spec", 15), ("Instruction quality", "quality", 30), ("Safety", "safety", 15), ("Curation", "curation", 5)]
    for r in recs:
        s, c = r["s"], r["c"]; root = "../../"
        owner = s["repo"].split("/")[0]; pushed = (meta.get(s["repo"]) or {}).get("pushed", "")[:10]
        good = sentences(s["description"]) or [re.sub(r"\s+", " ", s["description"])[:240]]
        bars = "".join(f'<div class="bar"><span>{n}</span><i><b style="width:{min(100, s[k] / mx * 100):.0f}%"></b></i><span>{s[k]:g}/{mx}</span></div>' for n, k, mx in parts)
        path = os.path.join(ROOT, s["local_path"], "SKILL.md")
        md = safe_md(open(path, encoding="utf-8", errors="replace").read()) if os.path.exists(path) else "<p>SKILL.md not available.</p>"
        sim = [x for x in recs if x["v"] == r["v"] and x is not r]
        sim.sort(key=lambda x: x["rank"])
        i0 = next((i for i, x in enumerate(sim) if x["rank"] > r["rank"]), 0); sim = (sim[i0:] + sim[:i0])[:4]
        simh = "".join(f'<a href="{root}skills/{x["slug"]}/"><b>{E(x["name"])}</b><small>{E(x["summary"])}</small></a>' for x in sim)
        badges = ('<span class="hot">New this week</span>' if r["new"] else "") + f'<span>{E(r["vtitle"])}</span><span class="hot">#{r["rank"]} in {E(r["vtitle"])}</span><span>Score {r["score"]:g}/100</span><span>{E(s["license"] or "See source")}</span><span>★ {stars_fmt(s["stars"])}</span>' + ('<span class="hot">Top pick</span>' if s.get("pinned") else "")
        body = f'''<div class="wrap"><p class="crumbs"><a href="{root}">Home</a> / <a href="{root}browse.html#browse">{E(r["vtitle"])}</a> / {E(r["name"])}</p>
<div class="sp-head"><h1>{E(r["name"])}</h1><p class="lead">{E(r["summary"])}</p><div class="badges">{badges}</div></div>
<div class="getbox" id="get"><h2>Get this skill</h2>{install_block(r, root=root)}</div>{SAMPLES_LINK.format(root=root) if r["slug"] == "cinematic-film" else ""}
<div class="sp-grid"><div><h2 style="font-size:1.7rem">What it’s good for</h2><ul class="good">{"".join(f"<li>{E(g)}</li>" for g in good)}</ul>
<p><b>Best for:</b> {E(c["who_its_for"])}<br><b>You get:</b> {E(c["you_get"])}</p><p><b>Try this in Claude:</b></p><pre class="try">{E(c["try_this"])}</pre>
<button class="btn ghost" type="button" data-copy="{E(c["try_this"])}">{I_COPY}<span>Copy prompt</span></button>
{skill_next(r, in_autopilots, root)}
<details class="skillmd"><summary>Read the full SKILL.md</summary><p class="note">This is the skill’s own instruction file, shown as plain text for you to read. It is what Claude follows.</p><div class="md">{md}</div></details></div>
<aside><div class="panel-box"><h3 style="font-size:1.4rem">Details</h3><dl class="kv"><dt>Author</dt><dd><a href="https://github.com/{E(owner)}">{E(owner)}</a></dd><dt>Source</dt><dd><a href="{E(s["url"])}">{E(s["repo"])}</a></dd>
<dt>Licence</dt><dd>{E(s["license"] or "See source")}</dd><dt>Stars</dt><dd>{s["stars"]:,}</dd><dt>Updated</dt><dd>{E(pushed or "see source")}</dd><dt>Level</dt><dd>{E(c["level"])}</dd><dt>Needs</dt><dd>{E(", ".join(c["needs"]))}</dd></dl></div>
{used_in(r, in_autopilots, root)}<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Score breakdown</h3><div class="bars">{bars}</div><p class="note" style="margin-top:12px"><a href="{REPO}/blob/main/METHODOLOGY.md">How we score</a></p></div></aside></div>
<h2 style="font-size:1.7rem;margin-top:48px">Similar skills</h2><div class="sim">{simh}</div><p class="note" style="margin:30px 0 60px">Credit: <a href="{E(s["url"])}">{E(s["repo"])}</a> by {E(owner)}. Licensed {E(s["license"] or "as stated at the source")}. A copy of the licence and a SOURCE.md are inside the download. Want suggestions like this automatically? <a href="{root}browse.html#scout">Get Skill Scout</a>.</p></div>'''
        d = os.path.join(SITE, "skills", r["slug"]); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(f'{r["name"]} · skillworld', r["summary"], body, root, f'skills/{r["slug"]}/'))

    # --- autopilot pages ---
    by_name = {}
    for r in recs: by_name.setdefault(r["name"], r)
    skills_by_name = {s["name"]: s for s in win}
    every_job = SP.all_jobs(autopilots)
    for rc in autopilots:
        root = "../../"
        flow_h = autopilot_flow(rc, root, by_name)
        credits = "".join(f'<li><a href="{E(skills_by_name[n]["url"])}">{E(n)}</a> by {E(skills_by_name[n]["repo"].split("/")[0])} ({E(skills_by_name[n]["license"] or "see source")})</li>' for n in rc["skills"] if n in skills_by_name)
        exd = os.path.join(ROOT, "autopilots", rc["slug"], "examples")
        ex_h = ""
        if os.path.isdir(exd):
            ip = os.path.join(exd, "input.md")
            files = sorted(f for f in os.listdir(exd) if f not in ("input.md", "RUN-NOTES.md") and os.path.isfile(os.path.join(exd, f)))
            first = next((f for f in rc["outputs"] if f.endswith(".md") and os.path.exists(os.path.join(exd, f))), None)
            before = safe_md(open(ip, encoding="utf-8", errors="replace").read(), 40) if os.path.exists(ip) else ""
            after = safe_md(open(os.path.join(exd, first), encoding="utf-8", errors="replace").read(), 60) if first else ""
            fl = "".join(f'<li><a href="{REPO}/blob/main/autopilots/{rc["slug"]}/examples/{E(f)}">{E(f)}</a></li>' for f in files)
            ex_h = (f'<h2 style="font-size:1.7rem;margin-top:48px">A real example, before and after</h2><p class="note">A made-up input run through this autopilot. Outputs are drafts to show what you get.</p>'
                    f'<div class="ba"><div class="panel-box"><h3 style="font-size:1.4rem">Before: what you give it</h3><div class="md">{before}</div></div>'
                    f'<div class="panel-box"><h3 style="font-size:1.4rem">After: {E(first or "the result")}</h3><div class="md">{after}</div></div></div>'
                    f'<details class="more"><summary>All {len(files)} example files</summary><ul class="news">{fl}</ul></details>') if before or after else ""
        first_h = next_h = paths_h2 = ""
        firsts = [x for x in rc.get("before", []) if x in built] + [a_ for a_ in built if any(n_["autopilot"] == rc["slug"] for n_ in built[a_].get("next", []))]
        firsts = list(dict.fromkeys(firsts))
        if firsts: first_h = '<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Do this first</h3><ul class="news">' + "".join(f'<li><a href="{root}autopilots/{x}/">{E(built[x]["title"])}</a></li>' for x in firsts) + '</ul><p class="note">Optional. If you have run it, this autopilot offers to reuse its files.</p></div>'
        nexts = [n_ for n_ in rc.get("next", []) if n_["autopilot"] in built]
        if nexts: next_h = '<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Do this next</h3><ul class="news">' + "".join(f'<li><a href="{root}autopilots/{n_["autopilot"]}/">{E(built[n_["autopilot"]]["title"])}</a><small>{E(n_["why"])}</small></li>' for n_ in nexts) + '</ul></div>'
        mine = [pt for pt in paths if rc["slug"] in pt["autopilots"]]
        if mine: paths_h2 = '<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Part of these paths</h3>' + "".join(path_card(pt, built, flows_by_slug, root) for pt in mine) + '</div>'
        warn = ('<p class="note"><b>Please note:</b> this autopilot produces legal or financial material. Treat the result as a draft for a qualified professional to review.</p>' if rc.get("sensitive") else "")
        gets = "".join(f"<li>{E(o)}</li>" for o in rc["outputs"])
        body = f"""<div class="wrap"><p class="crumbs"><a href="{root}">Home</a> / <a href="{root}browse.html#autopilots">Autopilots</a> / {E(rc["title"])}</p>
<div class="sp-head"><h1>{E(rc["title"])}</h1><p class="lead">{E(rc["one_liner"])}</p><div class="badges"><span class="hot">Free</span><span>For {E(rc["audience"])}</span><span>About {E(rc["time_estimate"])}</span><span>{len(rc["steps"])} steps</span><span>{len(rc["skills"])} skills</span></div>
{mini_flow(rc)}
<div class="startrow"><span class="lbl">Start line</span>{start_line(rc["slug"])}{health_line(rc["slug"])}</div><p class="note">No install needed: <b>Copy</b>, then paste into Claude or another AI that can open links.</p></div>
<div class="getbox" id="get"><h2>Get this autopilot</h2>{autopilot_install(rc, root)}{SP.switching_line()}</div>
<div class="sp-grid"><div><h2 style="font-size:1.7rem">What you get</h2><ul class="good">{gets}</ul>{warn}{chips_line(rc)}
<h2 id="how" style="font-size:1.7rem;margin-top:36px;scroll-margin-top:80px">How it runs</h2>{flow_h}
<p><b>Try this in Claude:</b></p><pre class="try">{E(rc["first_prompt"])}</pre>{connect_table(rc)}</div>
<aside><div class="panel-box"><h3 style="font-size:1.4rem">What you need</h3><p class="note">{E(", ".join(rc["needs"]))}. Claude asks for the rest when you start.</p></div>{first_h}{next_h}{paths_h2}
<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Skills inside</h3><ul class="news">{credits}</ul><p class="note">Each keeps its own licence. Credit goes to its authors.</p></div>
<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">How did it go?</h3><p class="note"><a href="{REPO}/issues/new?template=autopilot-feedback.yml">Tell us how it went</a> · <a href="{REPO}/issues/new?template=request-an-autopilot.yml">Request an autopilot</a></p></div></aside></div>
{ex_h}<p class="note" style="margin:30px 0 60px">Want suggestions like this automatically? <a href="{root}browse.html#scout">Get Skill Scout</a>.</p></div>"""
        job = every_job[rc["slug"]]
        top = PP.job_top(rc, job, root)
        bad = SP.plain_words(top, new=True)
        assert not bad, f"engineer words at the top of {rc['slug']}: {bad}"
        body = (f'<!--top-->{top}<!--/top--><section class="devpart"><div class="in"><details class="more dev"><summary>For developers</summary>'
                + body.replace(f'<h1>{E(rc["title"])}</h1>', f'<h2>{E(rc["title"])}</h2>') + '</details></div></section>')
        d = os.path.join(SITE, "autopilots", rc["slug"]); os.makedirs(d)
        page_ = os.path.join(exd, "launch.html")
        if os.path.exists(page_): shutil.copy(page_, os.path.join(d, "example.html"))
        for ext in ("mp4", "jpg"):
            film = os.path.join(ROOT, "docs", "samples", f'{rc["slug"]}.{ext}')
            if os.path.exists(film): shutil.copy(film, os.path.join(d, f"sample.{ext}"))
        open(os.path.join(d, "index.html"), "w").write(page(f'{PP.words()[rc["slug"]]["card"]} · skillworld', rc["one_liner"], body, root, f'autopilots/{rc["slug"]}/', plain=True, dev=True, scripts=("app.js", "start.js", "home.js")))

    # --- section pages ---
    for sid, title, helptxt, rs in secs:
        root = "../../"
        cards = "".join(autopilot_card(rc, root, today=today) for rc in rs)
        body = (f'<div class="wrap"><p class="crumbs"><a href="{root}">Home</a> / <a href="{root}browse.html#autopilots">Autopilots</a> / {E(title)}</p>'
                f'<div class="sp-head"><h1>{E(title)}</h1><p class="lead">{E(helptxt)}</p></div>{journey(sid, sec_of, built, root)}<div class="rgrid">{cards}</div>{section_get(sid, rs, root)}'
                f'<p class="note">Claude Code, all of them in one command:</p>{cmd("curl -fsSL " + BASE + "/install.sh | bash -s -- --section " + sid)}'
                f'<p class="note" style="margin:30px 0 60px"><a href="{root}browse.html#autopilots">See every section</a> · <a href="{REPO}/issues/new?template=request-an-autopilot.yml">Request an autopilot</a></p></div>')
        d = os.path.join(SITE, "autopilots", sid); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(page(f"{title} autopilots · skillworld", helptxt, body, root, f"autopilots/{sid}/"))

    # --- workflow pages ---
    goal_names = J("site_src/simple.json")["goals"]
    for f in flows:
        root = "../../"
        def it_h(it):
            if "autopilot" in it:
                rr = next((x for x in autopilots if x["slug"] == it["autopilot"]), None)
                return f'<li>Autopilot: <a href="{root}autopilots/{it["autopilot"]}/">{E(rr["title"] if rr else it["autopilot"])}</a></li>'
            sk_ = by_name.get(it["skill"])
            return f'<li>Skill: <a href="{root}skills/{sk_["slug"]}/">{E(it["skill"])}</a></li>' if sk_ else f'<li>Skill: {E(it["skill"])}</li>'
        stg = ""
        for n, s_ in enumerate(f["stages"], 1):
            tags = (f'<em class="tg">repeats {E(s_["repeat"])}</em>' if s_.get("repeat") else "") + ('<em class="tg">side by side</em>' if s_.get("parallel") and len(s_["run"]) > 1 else "")
            stg += node("work", str(n), E(s_["title"]) + tags, f'<ul class="fparts{" par" if s_.get("parallel") and len(s_["run"]) > 1 else ""}">{"".join(it_h(i) for i in s_["run"])}</ul>')
            if s_.get("gate"):
                stg += node("stop", svg(FI["stop"]), "You decide", f'<small>{E(s_["gate"]["ask"])}</small>')
        credits = "".join(f'<li><a href="{E(skills_by_name[n]["url"])}">{E(n)}</a> by {E(skills_by_name[n]["repo"].split("/")[0])} ({E(skills_by_name[n]["license"] or "see source")})</li>' for n in f["skills"] if n in skills_by_name)
        warn = ('<p class="note"><b>Please note:</b> parts of this workflow produce legal or financial drafts. Treat them as drafts for a qualified professional to review.</p>' if f.get("sensitive") else "")
        exd = os.path.join(ROOT, "orchestrations", f["slug"], "examples")
        ex_h = ""
        if os.path.isdir(exd) and os.listdir(exd):
            fl = "".join(f'<li><a href="{REPO}/blob/main/orchestrations/{f["slug"]}/examples/{E(x)}">{E(x)}</a></li>' for x in sorted(os.listdir(exd)) if os.path.isfile(os.path.join(exd, x)))
            sp = os.path.join(exd, "STATE-final.md")
            st_h = safe_md(open(sp, encoding="utf-8", errors="replace").read(), 60) if os.path.exists(sp) else ""
            ex_h = (f'<h2 style="font-size:1.7rem;margin-top:48px">A real run, with its saved progress</h2><p class="note">A made-up goal run through this workflow. This is the STATE.md it kept, so you can see how it resumes.</p>'
                    f'<div class="panel-box"><div class="md">{st_h}</div></div><details class="more"><summary>All example files</summary><ul class="news">{fl}</ul></details>')
        body = f"""<div class="wrap"><p class="crumbs"><a href="{root}">Home</a> / <a href="{root}browse.html#workflows">Workflows</a> / {E(f["title"])}</p>
<div class="sp-head"><h1>{E(f["title"])}</h1><p class="lead">{E(f["one_liner"])}</p><div class="badges"><span class="hot">Free</span><span>For {E(f["audience"])}</span><span>{E(f["duration"])}</span><span>{count(len(f["stages"]), "stage")}</span><span>{count(len(f["autopilots"]), "autopilot")}</span></div></div>
<div class="tlbig">{timeline(f)}{GATE_KEY if any(s_.get("gate") for s_ in f["stages"]) else ""}</div>
<div class="getbox" id="get"><h2>Get this workflow</h2>{flow_install(f, root)}</div>
<div class="sp-grid"><div><h2 style="font-size:1.7rem">The stages</h2><ol class="flow">{node("you", svg(FI["you"]), "You give it your goal")}{stg}{node("done", svg(FI["done"]), "Your files and a saved STATE.md")}</ol>{warn}
<p><b>Try this in Claude:</b></p><pre class="try">{E(f["first_prompt"])}</pre></div>
<aside><div class="panel-box"><h3 style="font-size:1.4rem">How it behaves</h3><ul class="news"><li>Shows you the map first and waits for a yes</li><li>Saves progress to STATE.md after every stage</li><li>Stops at every decision</li><li>Never publishes, sends or spends for you</li></ul></div>
<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">Skills inside</h3><ul class="news">{credits}</ul><p class="note">Each keeps its own licence. Credit goes to its authors.</p></div>
<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.4rem">How far did you get?</h3><p class="note"><a href="{REPO}/issues/new?template=workflow-feedback.yml">Tell us where it worked or broke</a></p></div></aside></div>
{ex_h}<p class="note" style="margin:30px 0 60px">Want suggestions like this automatically? <a href="{root}browse.html#scout">Get Skill Scout</a>.</p></div>"""
        top = PP.goal_top(f, root)
        bad = SP.plain_words(top, new=True)
        assert not bad, f"engineer words at the top of {f['slug']}: {bad}"
        body = (f'<!--top-->{top}<!--/top--><section class="devpart"><div class="in"><details class="more dev"><summary>For developers</summary>'
                + body.replace(f'<h1>{E(f["title"])}</h1>', f'<h2>{E(f["title"])}</h2>') + '</details></div></section>')
        d = os.path.join(SITE, "workflows", f["slug"]); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(f'{goal_names[f["slug"]]["heading"]} · skillworld', f["one_liner"], body, root, f'workflows/{f["slug"]}/', plain=True, dev=True, scripts=("app.js", "start.js", "home.js")))

    # --- old URLs: /recipes/... redirects to /autopilots/... (static pages, no JavaScript needed) ---
    def redirect_page(rel_new, abs_new):
        return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Recipes are now Autopilots · skillworld</title>'
                f'<meta http-equiv="refresh" content="0; url={E(rel_new)}"><link rel="canonical" href="{E(abs_new)}"><meta name="robots" content="noindex">'
                f'<script>location.replace({json.dumps(rel_new)}+location.hash)</script></head><body><p>Recipes are now Autopilots. <a href="{E(rel_new)}">Continue to the new page</a>.</p></body></html>')
    old_to_new = {"": ("../browse.html#autopilots", f"{BASE}/browse.html#autopilots")}
    for x in [r["slug"] for r in autopilots] + [x_[0] for x_ in secs]: old_to_new[x] = (f"../../autopilots/{x}/", f"{BASE}/autopilots/{x}/")
    for old, (rel_new, abs_new) in old_to_new.items():
        d = os.path.join(SITE, "recipes", old) if old else os.path.join(SITE, "recipes")
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(redirect_page(rel_new, abs_new))

    # --- sitemap / robots ---
    urls = [f"{BASE}/", f"{BASE}/jobs/", f"{BASE}/goals/", f"{BASE}/companies/", f"{BASE}/browse.html"] + [f'{BASE}/autopilots/{x["slug"]}/' for x in autopilots] + [f'{BASE}/autopilots/{x[0]}/' for x in secs] + [f'{BASE}/workflows/{x["slug"]}/' for x in flows] + [f'{BASE}/skills/{r["slug"]}/' for r in recs]
    open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
    open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    update_readme(readme_blocks(autopilots, secs, paths, flows))
    todo = sorted(k for k, w in PP.words().items() if w.get("unworded"))
    if todo: print(f"::warning::{len(todo)} job(s) need plain wording in site_src/simple.json (the page uses the job's own words until then): {', '.join(todo)}")
    print(f"site built: {len(flows)} workflows, {len(autopilots)} autopilots, {len(recs)} skill pages, {nz} zips, {len(bundle_info) + 1} bundles, {len(packs)} packs")

if __name__ == "__main__":
    main()
