#!/usr/bin/env python3
"""Build the static website into site/ (plain HTML/CSS/JS, no build tooling, standard library only).

Inputs : data/*.json, CHANGELOG.md, curation.json, dist/zips, dist/packs, skills/**/SKILL.md, site_src/*
Outputs: site/index.html, site/skills/<slug>/index.html, site/downloads/*.zip (+ bundles, checksums.txt),
         site/install.sh, site/install.ps1, site/skills.json, site/sitemap.xml, site/robots.txt
"""
import ast, datetime as dt, fnmatch, hashlib, html, json, os, re, shutil, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="currentColor"/><path d="M16 6l2.6 7.4L26 16l-7.4 2.6L16 26l-2.6-7.4L6 16l7.4-2.6z" fill="#fff"/></svg>'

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
THEME_JS = "(function(){try{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t)}catch(e){document.documentElement.setAttribute('data-theme','light')}})()"
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%237c4a2d'/%3E%3Cpath d='M16 6l2.6 7.4L26 16l-7.4 2.6L16 26l-2.6-7.4L6 16l7.4-2.6z' fill='%23fff'/%3E%3C/svg%3E"

def fonts_html(root):
    # Fonts are self-hosted (site_src/fonts); preload the two used above the fold.
    return (f'<link rel="icon" href="{FAVICON}">'
            f'<link rel="preload" href="{root}fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="preload" href="{root}fonts/inter.woff2" as="font" type="font/woff2" crossorigin>')
FOOT = ""
PRERENDER = 24   # cards in the HTML; the rest are added from skills.json by app.js (keeps the DOM small)

def page(title, desc, body, root, path):
    canon = f"{BASE}/{path}"
    nav = (f'<header class="top"><div class="wrap"><a class="logo" href="{root or "./"}">{LOGO} skillworld</a><nav class="nav" aria-label="Main">'
           f'<a class="hide-s" href="{root}#browse">Browse</a><a class="hide-s" href="{root}#install">Install</a><a class="hide-s" href="{root}#how-we-rank">How we rank</a>'
           f'<a href="{REPO}">GitHub</a><button id="theme" class="iconbtn" aria-label="Toggle dark mode" type="button">'
           f'<span class="moon">{I_MOON}</span><span class="sun">{I_SUN}</span></button></nav></div></header>')
    foot = (f'<footer><div class="wrap"><div class="cols"><div><a class="logo" href="{root or "./"}">{LOGO} skillworld</a>'
            f'<p>The best Agent Skills on GitHub, tested, ranked and refreshed every day.</p>'
            f'<p>Each skill keeps its original licence, and the credit goes to its authors. We curate; we do not claim ownership.</p></div>'
            f'<div><p><a href="{REPO}">GitHub</a> · <a href="{REPO}/issues/new?template=suggest-a-repo.md">Suggest a repo</a> · <a href="{REPO}/blob/main/METHODOLOGY.md">Methodology</a></p>'
            f'<p id="foot">{E(FOOT)}</p></div></div></div></footer>')
    return (f'<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">'
            f'<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">'
            f'<meta name="twitter:card" content="summary"><meta name="theme-color" content="#fbf8f3">'
            f'<script>{THEME_JS}</script>{fonts_html(root)}<link rel="stylesheet" href="{root}style.css"></head><body>'
            f'<a class="skip" href="#main">Skip to content</a>{nav}<main id="main">{body}</main>{foot}<script src="{root}app.js" defer></script></body></html>')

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
        app_first = '<p>Find a skill above, open it, and press <b>Download .zip</b>. Do not unzip the file; Claude wants it as it is.</p>'
        code1 = cmd(sh + "<skill-name>")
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
            f'<p>Paste this in your terminal (macOS or Linux). It checks the download, then puts the skill in <code>~/.claude/skills/</code>.</p>{code1}'
            f'<p class="note">On Windows, use PowerShell:</p>{win}{manual}</div>')
    if s:
        allp = (f'<div id="p3-{uid}" role="tabpanel" aria-labelledby="t3-{uid}" class="panel" hidden><h3>Want a whole set?</h3>'
                f'<p>Grab the <a href="{root}downloads/bundles/top-25.zip">Starter pack (top 25)</a>, or see <a href="{root}#install">the home page</a> for one-line commands for a category or the full catalogue.</p></div>')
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

def main():
    global FOOT
    titles = vertical_titles()
    cards = {c["name"]: c for c in J("data/cards.json")}
    dls = {d["folder"]: d for d in J("data/downloads.json")}
    summary = J("data/summary.json")
    allsk = J("data/skills.json")
    curation = J("curation.json")
    meta = {m["repo"]: m for m in J("data/repo-meta.json")}
    packs = J("data/packs.json") if os.path.exists(os.path.join(ROOT, "data/packs.json")) else []
    today = summary["updated"][:10]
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
    is_new = lambda p: bool(seen.get(p)) and 0 <= (tdate - dt.date.fromisoformat(seen[p])).days <= 7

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
                         summary=c["one_liner"], rank=s["vertical_rank"], score=s["score"], seen=seen.get(s["local_path"], ""), new=is_new(s["local_path"])))

    # --- output dirs and static files ---
    shutil.rmtree(SITE, ignore_errors=True)
    for sub in ("downloads/bundles", "downloads/packs", "skills"): os.makedirs(os.path.join(SITE, sub))
    shutil.copy(os.path.join(SRC, "app.js"), os.path.join(SITE, "app.js"))
    open(os.path.join(SITE, "style.css"), "w").write(open(os.path.join(SRC, "fonts.css")).read() + open(os.path.join(SRC, "style.css")).read())
    shutil.copytree(os.path.join(SRC, "fonts"), os.path.join(SITE, "fonts"))
    for f in ("install.sh", "install.ps1"):
        open(os.path.join(SITE, f), "w", newline="\n").write(open(os.path.join(SRC, f)).read().replace("__BASE__", BASE))
    open(os.path.join(SITE, ".nojekyll"), "w").write("")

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
                f'<div class="meta"><span class="tag">{E(r["vtitle"])}</span><span class="rank">#{r["rank"]} · {r["score"]:g}</span>'
                f'<span>{E(s["repo"])} ★ {stars_fmt(s["stars"])}</span><span>{E(s["license"] or "see source")}</span></div>'
                f'<a class="btn" href="skills/{r["slug"]}/#get">Get this skill</a></article>')
    tiles = ""
    for gk, gt, gb, gv, gi in GROUPS:
        rs = [r for r in recs if r["v"] in gv]
        if not rs: continue
        tiles += (f'<button class="tile" type="button" data-g="{gk}" aria-pressed="false"><div class="ti">{svg(gi)}<span class="n">{len(rs)}</span></div>'
                  f'<b>{E(gt)}</b><small>{E(gb)}</small></button>')
    pills = '<button class="pill" type="button" data-g="" aria-pressed="true">All</button>' + "".join(
        f'<button class="pill" type="button" data-g="{g[0]}" aria-pressed="false">{E(g[1])}</button>' for g in GROUPS)
    drift = "".join(f'<span><i></i>{E(r["name"])}</span>' for r in [x for x in recs if x["level"] != "engineer"][:6])
    chips = "".join(f'<button class="chip" type="button" aria-pressed="false">{E(t)}</button>' for t in ["Write a cover letter", "Make slides", "Analyse a spreadsheet", "Plan a trip", "Review a contract"])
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
    home = f'''<section class="hero" id="home"><div class="drift" aria-hidden="true">{drift}</div>
<div class="wrap"><p class="eyebrow">Agent Skills for Claude</p><h1>Teach Claude <em>new skills</em> in one click.</h1>
<p class="sub">The best Agent Skills on GitHub, tested, ranked and refreshed every day.</p>
<div class="search" role="search">{I_SEARCH}<input id="q" type="search" placeholder="What do you want Claude to get better at?" aria-label="Search skills" autocomplete="off"></div>
<div class="chips" aria-label="Example searches">{chips}</div>
<div class="stats"><div><b>{len(recs)}</b>skills</div><div><b>{summary["repos"]}</b>source repos</div><div><b>{E(today)}</b>last updated</div></div></div></section>
<section class="tight"><div class="wrap"><p class="eyebrow">What is a skill?</p><h2>A small pack of know-how.</h2>
<div class="three"><div class="card3">{ico('<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6"/>')}<p>A skill is a small instruction pack that teaches Claude how to do one job really well.</p></div>
<div class="card3">{ico('<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>')}<p>You add it once, and Claude uses it automatically whenever that job comes up.</p></div>
<div class="card3">{ico('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>')}<p>Every skill here is open-source, permissively licensed and checked by our ranking.</p></div></div></div></section>
<section><div class="wrap"><p class="eyebrow">How it works</p><h2>Find it. Download it. Add it to Claude.</h2>
<div class="steps"><div class="step"><div class="art" aria-hidden="true"><div class="mock-search">{svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', 16)} make slides<b></b></div></div><h3>Find a skill</h3><p>Search for the job, or browse by category.</p></div>
<div class="step"><div class="art" aria-hidden="true"><div class="mock-dl">{I_DL}</div></div><h3>Download it</h3><p>One button gives you a small ZIP file. No need to unzip it.</p></div>
<div class="step"><div class="art" aria-hidden="true"><div class="mock-tog">pptx <i></i></div></div><h3>Add it to Claude</h3><p>Upload the ZIP in Claude and switch it on. That is it.</p></div></div></div></section>
<section id="browse"><div class="wrap"><p class="eyebrow">Browse by category</p><h2>Six places to start.</h2><div class="tiles">{tiles}</div></div></section>
<section id="list" class="tight"><div class="wrap"><h2 id="listtitle">All skills</h2>
<div class="pills" id="pills" role="group" aria-label="Category">{pills}</div><div class="pills sub" id="subs" role="group" aria-label="Sub-category" hidden></div>
<div class="count" id="count" aria-live="polite">{len(recs)} skills</div>
<div class="grid" id="grid">{"".join(card(r) for r in recs[:PRERENDER])}</div><div class="empty" id="empty" hidden>No skill matches that yet. Try a simpler word, or <a href="{REPO}/issues/new?template=suggest-a-repo.md">suggest a repo</a>.</div></div></section>
<section id="install"><div class="wrap"><div class="install"><p class="eyebrow">Install in 60 seconds</p><h2>Three ways in. Pick yours.</h2>{install_block(None, packs, bundle_info)}</div></div></section>
<section id="how-we-rank"><div class="wrap"><p class="eyebrow">How we rank</p><h2>Scored the same way, every day.</h2>
<p class="lead">Every skill gets a score out of 100. We compare skills that do the same job and keep only the best one, so you are not wading through copies.</p>
<div class="two"><div class="panel-box"><h3>What counts</h3><div class="bars">{rbars}</div><p class="note" style="margin-top:16px"><a href="{REPO}/blob/main/METHODOLOGY.md">Read the full method</a>. People review the list too, and can remove or pin skills.</p></div>
<div class="panel-box"><h3>What’s new · {E(news_h)}</h3><ul class="news">{news or "<li>No changes today.</li>"}</ul><p class="note"><a href="{REPO}/blob/main/CHANGELOG.md">See the full changelog</a></p></div></div></div></section>'''
    open(os.path.join(SITE, "index.html"), "w").write(page("skillworld: teach Claude new skills in one click", "The best Agent Skills on GitHub, tested, ranked and refreshed every day. Find one, download it, add it to Claude.", home, "", ""))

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
        body = f'''<div class="wrap"><p class="crumbs"><a href="{root}">Home</a> / <a href="{root}#browse">{E(r["vtitle"])}</a> / {E(r["name"])}</p>
<div class="sp-head"><h1>{E(r["name"])}</h1><p class="lead">{E(r["summary"])}</p><div class="badges">{badges}</div></div>
<div class="getbox" id="get"><h2>Get this skill</h2>{install_block(r, root=root)}</div>
<div class="sp-grid"><div><h2 style="font-size:1.7rem">What it’s good for</h2><ul class="good">{"".join(f"<li>{E(g)}</li>" for g in good)}</ul>
<p><b>Best for:</b> {E(c["who_its_for"])}<br><b>You get:</b> {E(c["you_get"])}</p><p><b>Try this in Claude:</b></p><pre class="try">{E(c["try_this"])}</pre>
<button class="btn ghost" type="button" data-copy="{E(c["try_this"])}">{I_COPY}<span>Copy prompt</span></button>
<details class="skillmd"><summary>Read the full SKILL.md</summary><p class="note">This is the skill’s own instruction file, shown as plain text for you to read. It is what Claude follows.</p><div class="md">{md}</div></details></div>
<aside><div class="panel-box"><h3 style="font-size:1.2rem">Details</h3><dl class="kv"><dt>Author</dt><dd><a href="https://github.com/{E(owner)}">{E(owner)}</a></dd><dt>Source</dt><dd><a href="{E(s["url"])}">{E(s["repo"])}</a></dd>
<dt>Licence</dt><dd>{E(s["license"] or "See source")}</dd><dt>Stars</dt><dd>{s["stars"]:,}</dd><dt>Updated</dt><dd>{E(pushed or "see source")}</dd><dt>Level</dt><dd>{E(c["level"])}</dd><dt>Needs</dt><dd>{E(", ".join(c["needs"]))}</dd></dl></div>
<div class="panel-box" style="margin-top:18px"><h3 style="font-size:1.2rem">Score breakdown</h3><div class="bars">{bars}</div><p class="note" style="margin-top:12px"><a href="{REPO}/blob/main/METHODOLOGY.md">How we score</a></p></div></aside></div>
<h2 style="font-size:1.7rem;margin-top:48px">Similar skills</h2><div class="sim">{simh}</div><p class="note" style="margin:30px 0 60px">Credit: <a href="{E(s["url"])}">{E(s["repo"])}</a> by {E(owner)}. Licensed {E(s["license"] or "as stated at the source")}. A copy of the licence and a SOURCE.md are inside the download.</p></div>'''
        d = os.path.join(SITE, "skills", r["slug"]); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(f'{r["name"]} · skillworld', r["summary"], body, root, f'skills/{r["slug"]}/'))

    # --- sitemap / robots ---
    urls = [f"{BASE}/"] + [f'{BASE}/skills/{r["slug"]}/' for r in recs]
    open(os.path.join(SITE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>")
    open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"site built: {len(recs)} skill pages, {nz} zips, {len(bundle_info) + 1} bundles, {len(packs)} packs")

if __name__ == "__main__":
    main()
