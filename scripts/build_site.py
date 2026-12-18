#!/usr/bin/env python3
"""Build the static website into site/ from data/*.json (plain HTML/CSS/JS, no build tooling)."""
import ast, datetime as dt, html, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "https://github.com/Hitendra1632/skillworld"
J = lambda p: json.load(open(os.path.join(ROOT, p)))

def vertical_titles():
    src = open(os.path.join(ROOT, "scripts", "evaluate.py")).read()
    a = src.index("VERTICALS = ["); b = src.index("\n]\n", a) + 2
    return {v[0]: v[1] for v in ast.literal_eval(src[a + len("VERTICALS = "):b])}

def main():
    titles = vertical_titles()
    cards = {c["name"]: c for c in J("data/cards.json")}
    dls = {}
    for d in J("data/downloads.json"):
        if d.get("zip_file"): dls[d["folder"]] = d
    summary = J("data/summary.json")
    skills, lb = [], {}
    allsk = J("data/skills.json")
    for s in allsk:
        lb.setdefault(s["vertical"], []).append(s)
        if s["status"] != "winner": continue
        c = cards[s["name"]]; d = dls.get(s["local_path"])
        skills.append(dict(name=s["name"], vertical=s["vertical"], vertical_title=titles.get(s["vertical"], s["vertical"]),
            score=s["score"], repo=s["repo"], url=s["url"], folder=f"{REPO}/tree/main/{s['local_path']}",
            one_liner=c["one_liner"], who=c["who_its_for"], try_this=c["try_this"], you_get=c["you_get"], needs=c["needs"],
            level=c["level"], license=s["license"], desc=re.sub(r"\s+", " ", s["description"])[:300],
            risk=s["risk_flags"],
            download=(d["download_url"] if d and c["level"] != "engineer" and not d.get("too_large") else None)))
    skills.sort(key=lambda s: -s["score"])
    packs = J("data/packs.json") if os.path.exists(os.path.join(ROOT, "data/packs.json")) else []
    packs = [dict(name=p["name"], slug=p["slug"], forr=p["for"], skills=p["skills"], first_prompt=p["first_prompt"], download=p["download_url"]) for p in packs]
    board = {titles.get(v, v): [dict(name=s["name"], repo=s["repo"], score=s["score"], url=s["url"], win=s["status"] == "winner")
              for s in sorted(rows, key=lambda r: -r["score"])[:15]] for v, rows in sorted(lb.items())}
    upd = summary["updated"][:10]
    foot = f"Updated daily · {upd} · {summary['skills']:,} skills scored from {summary['repos']} repos"
    shutil.rmtree(SITE, ignore_errors=True); os.makedirs(SITE)
    json.dump(dict(skills=skills, packs=packs, board=board, footer=foot), open(os.path.join(SITE, "data.json"), "w"), ensure_ascii=False)
    open(os.path.join(SITE, "style.css"), "w").write(CSS)
    open(os.path.join(SITE, "app.js"), "w").write(JS)
    nav = f'<header><a class="logo" href="index.html">🌍 skillworld</a><nav><a href="index.html">Find a skill</a><a href="install.html">How to install</a><a href="leaderboard.html">Leaderboard</a><a href="{REPO}">GitHub</a></nav></header>'
    page = lambda title, body, js="": f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"></head><body>{nav}<main>{body}</main><footer id="foot">{html.escape(foot)}</footer>{js}</body></html>'
    home = '''<section class="hero"><h1>World's best skills. Updated every day.</h1>
<p>Skills teach Claude how to do a job well. Search, download, upload to Claude. No code needed.</p>
<input id="q" type="search" placeholder="What do you want help with? (try “resume”, “landing page”, “contract”)" autofocus>
<label class="chk"><input id="ben" type="checkbox" checked> Only skills anyone can use (hide developer skills)</label></section>
<section id="packsec"><h2>Starter packs by role</h2><div id="packs" class="tiles"></div></section>
<section><h2 id="rt">Skills</h2><div id="results" class="grid"></div></section>
<dialog id="dlg"></dialog>'''
    open(os.path.join(SITE, "index.html"), "w").write(page("skillworld: world's best skills", home, '<script src="app.js"></script><script>home()</script>'))
    inst = open(os.path.join(ROOT, "INSTALL.md")).read()
    open(os.path.join(SITE, "install.html"), "w").write(page("How to install a skill in Claude", f'<article class="doc">{md(inst)}</article>'))
    open(os.path.join(SITE, "leaderboard.html"), "w").write(page("Leaderboard", '<h1>Leaderboard</h1><p>Top 15 per category. ✅ = in the final set. Scores are out of 100 (<a href="'+REPO+'/blob/main/METHODOLOGY.md">how we score</a>).</p><div id="lb"></div>', '<script src="app.js"></script><script>board()</script>'))
    open(os.path.join(SITE, ".nojekyll"), "w").write("")
    print(f"site built: {len(skills)} skills, {len(packs)} packs")

def md(t):
    """Tiny markdown to HTML for INSTALL.md (headings, lists, links, bold, code, paragraphs)."""
    out, para, lst = [], [], None
    def inline(x):
        x = html.escape(x)
        x = re.sub(r"`([^`]+)`", r"<code>\1</code>", x)
        x = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", x)
        x = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", x)
        x = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2).replace("README.md", REPO + "/blob/main/README.md")}">{m.group(1)}</a>', x)
        return x
    def flush():
        nonlocal para, lst
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
        if lst: out.append(f"</{lst}>"); lst = None
    for line in t.splitlines():
        if not line.strip(): flush(); continue
        m = re.match(r"(#+)\s+(.*)", line)
        if m: flush(); out.append(f"<h{len(m.group(1))}>{inline(m.group(2))}</h{len(m.group(1))}>"); continue
        m = re.match(r"\s*(\d+\.|-)\s+(.*)", line)
        if m:
            kind = "ol" if m.group(1)[0].isdigit() else "ul"
            if lst != kind:
                if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para = []
                if lst: out.append(f"</{lst}>")
                out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m.group(2))}</li>"); continue
        if lst: out.append(f"</{lst}>"); lst = None
        para.append(line.strip())
    flush()
    return "\n".join(out)

CSS = """*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1a1a1a;background:#fafaf7}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding:14px 20px;border-bottom:1px solid #e6e4dc;background:#fff;position:sticky;top:0;z-index:2}
.logo{font-weight:700;font-size:1.15rem;color:#1a1a1a;text-decoration:none}nav a{margin-left:16px;color:#444;text-decoration:none}nav a:hover{color:#b5481f}
main{max-width:1000px;margin:0 auto;padding:20px}h1{font-size:2rem;line-height:1.2}h2{margin-top:2rem}
.hero{text-align:center;padding:28px 0 8px}.hero input[type=search]{width:100%;max-width:640px;padding:14px 16px;font-size:1.05rem;border:2px solid #d9d6ca;border-radius:12px}
.chk{display:block;margin-top:10px;color:#555;font-size:.9rem}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.tile,.card{background:#fff;border:1px solid #e6e4dc;border-radius:12px;padding:14px;text-align:left;cursor:pointer;font:inherit;color:inherit}
.tile:hover,.card:hover{border-color:#b5481f}.tile b{display:block}.tile span{color:#666;font-size:.88rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}.card h3{margin:0 0 4px;font-size:1.02rem}.card p{margin:.2rem 0;color:#444;font-size:.93rem}
.badge{display:inline-block;font-size:.75rem;padding:2px 8px;border-radius:99px;background:#efece0;color:#555;margin:6px 6px 0 0}.score{background:#e3f1e3;color:#245a24}
dialog{max-width:640px;width:92%;border:none;border-radius:14px;padding:22px;box-shadow:0 10px 40px #0004}dialog::backdrop{background:#0006}
.btn{display:inline-block;background:#b5481f;color:#fff;padding:10px 16px;border-radius:9px;text-decoration:none;font-weight:600;border:0;cursor:pointer;font:inherit;font-weight:600}
.btn.alt{background:#efece0;color:#222}pre.try{white-space:pre-wrap;background:#f4f2ea;padding:12px;border-radius:8px;margin:6px 0}
.doc{max-width:720px}.doc code,code{background:#efece0;padding:1px 5px;border-radius:4px}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #e6e4dc;padding:6px 8px;text-align:left;font-size:.92rem}
details{margin:8px 0}summary{cursor:pointer;font-weight:600}footer{text-align:center;color:#777;padding:30px 10px;font-size:.88rem}"""

JS = r"""let D=null;
const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function load(){if(!D){D=await (await fetch('data.json')).json();$('#foot').textContent=D.footer}return D}
const SYN={contract:'nda agreement legal privacy',contracts:'nda agreement legal',resume:'resume cv portfolio career job',cv:'resume portfolio career',lawyer:'legal nda privacy',website:'landing page site seo',ads:'ad advertising creative',slides:'pptx presentation deck powerpoint',excel:'xlsx spreadsheet',word:'docx document',teacher:'syllabus lesson course',job:'career resume offer portfolio'};
const hay=s=>(s.name+' '+s.one_liner+' '+s.who+' '+s.try_this+' '+s.desc+' '+s.vertical_title).toLowerCase().split(/[^a-z0-9]+/);
function expand(t){return t.map(w=>w+' '+(SYN[w]||''))}
async function home(){await load();const q=$('#q'),ben=$('#ben');
 $('#packs').innerHTML=D.packs.map((p,i)=>`<button class="tile" data-p="${i}"><b>${esc(p.name)}</b><span>${esc(p.forr)}</span></button>`).join('');
 const run=()=>{const t=q.value.toLowerCase().split(/\s+/).filter(Boolean);
  let r=D.skills.filter(s=>(!ben.checked||s.level!=='engineer')&&(h=>expand(t).every(w=>w.trim().split(' ').some(x=>h.some(k=>k.startsWith(x)))))(hay(s)));
  $('#rt').textContent=t.length?`${r.length} skill${r.length==1?'':'s'} found`:'Top skills';
  $('#results').innerHTML=r.slice(0,60).map(s=>`<button class="card" data-s="${esc(s.name)}"><h3>${esc(s.name)}</h3><p>${esc(s.one_liner)}</p><span class="badge score">${s.score}</span><span class="badge">${esc(s.vertical_title)}</span></button>`).join('')||'<p>Nothing found. Try a simpler word.</p>'};
 q.oninput=run;ben.onchange=run;run();
 document.body.onclick=e=>{const c=e.target.closest('[data-s]'),p=e.target.closest('[data-p]'),cp=e.target.closest('[data-copy]');
  if(cp){navigator.clipboard.writeText(cp.dataset.copy);cp.textContent='Copied';return}
  if(c)show(D.skills.find(s=>s.name===c.dataset.s));if(p)pack(D.packs[+p.dataset.p]);
  if(e.target.id==='dlg')e.target.close()}}
function show(s){const d=$('#dlg');d.innerHTML=`<h2 style="margin-top:0">${esc(s.name)}</h2><p><b>${esc(s.one_liner)}</b></p>
<p>For: ${esc(s.who)}<br>You get: ${esc(s.you_get)}<br>Needs: ${esc(s.needs.join(', '))} · Level: ${esc(s.level)}</p>
<p>Try this in Claude:</p><pre class="try">${esc(s.try_this)}</pre><button class="btn alt" data-copy="${esc(s.try_this)}">Copy prompt</button>
<p><span class="badge score">Score ${s.score}/100</span><span class="badge">${esc(s.license||'see source')}</span></p>
<p>${s.download?`<a class="btn" href="${s.download}">⬇ Download for Claude</a> <a href="install.html">How to install</a>`:(s.risk&&s.risk.length?'No app download for this one: '+esc(s.risk.join('; '))+'. ':'This one is for developers (it needs a terminal), so there is no app download. ')+'<a href="'+s.folder+'">Get it on GitHub</a>.'}</p>
<p><a href="${s.folder}">View on GitHub</a> · Original author: <a href="${s.url}">${esc(s.repo)}</a></p><p><button class="btn alt" onclick="this.closest('dialog').close()">Close</button></p>`;d.showModal()}
function pack(p){const d=$('#dlg');const items=p.skills.map(n=>D.skills.find(s=>s.name===n)).filter(Boolean);
 d.innerHTML=`<h2 style="margin-top:0">${esc(p.name)} pack</h2><p>${esc(p.forr)}</p><ul>${items.map(s=>`<li><a href="#" data-s="${esc(s.name)}" onclick="event.preventDefault();show(D.skills.find(x=>x.name==='${esc(s.name)}'))"><b>${esc(s.name)}</b></a>: ${esc(s.one_liner)}</li>`).join('')}</ul>
<p>Try this first:</p><pre class="try">${esc(p.first_prompt)}</pre><p><a class="btn" href="${p.download}">⬇ Download the pack</a> <a href="install.html">How to install</a></p><p>The pack is a folder of skill ZIPs: unzip the pack, then upload each skill ZIP to Claude.</p><p><button class="btn alt" onclick="this.closest('dialog').close()">Close</button></p>`;d.showModal()}
async function board(){await load();$('#lb').innerHTML=Object.entries(D.board).map(([v,r])=>`<details><summary>${esc(v)}</summary><table>${r.map((s,i)=>`<tr><td>${i+1}</td><td>${s.win?'✅':''}</td><td><a href="${s.url}">${esc(s.name)}</a></td><td>${esc(s.repo)}</td><td>${s.score}</td></tr>`).join('')}</table></details>`).join('')}
"""

if __name__ == "__main__":
    main()
