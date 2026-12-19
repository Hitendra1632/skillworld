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
    nav = f'<header><a class="logo" href="index.html"><span class="mark">✦</span> skillworld</a><nav><a href="index.html">Find a skill</a><a href="install.html">How to install</a><a href="leaderboard.html">Leaderboard</a><a class="gh" href="{REPO}">★ GitHub</a></nav></header>'
    fonts = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
    page = lambda title, body, js="": f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#14102b"><title>{html.escape(title)}</title>{fonts}<link rel="stylesheet" href="style.css"></head><body><div class="bg"></div>{nav}<main>{body}</main><footer><div id="foot">{html.escape(foot)}</div><div class="fine">Built from open-source skills · every skill credits its author</div></footer>{js}</body></html>'
    nz = sum(1 for d in J("data/downloads.json") if d.get("zip_file"))
    home = f'''<section class="hero"><div class="pill"><span class="dot"></span> Updated every day</div>
<h1>The world's best <span class="grad">AI skills</span>,<br>ready in one minute.</h1>
<p class="sub">Skills teach Claude how to do a job well, like writing a contract, building a deck or planning a lesson. Search, download, upload. No code needed.</p>
<div class="searchbox"><span class="mag">⌕</span><input id="q" type="search" placeholder="What do you want help with?  Try “resume”, “landing page”, “contract”" autofocus></div>
<div class="chips" id="chips"><span>Popular:</span><button>resume</button><button>landing page</button><button>contract</button><button>slides</button><button>lesson plan</button><button>seo</button></div>
<label class="chk"><input id="ben" type="checkbox" checked> Only skills anyone can use (hide developer skills)</label>
<div class="stats"><div><b>{len(skills)}</b><span>best-in-class skills</span></div><div><b>{summary['skills']:,}</b><span>skills compared</span></div><div><b>{nz}</b><span>one-click downloads</span></div><div><b>{summary['repos']}</b><span>source repos</span></div></div></section>
<section class="steps"><div class="step"><i>1</i><h3>Find</h3><p>Search for the job you need done, or start from a pack for your role.</p></div><div class="step"><i>2</i><h3>Download</h3><p>Grab the skill as a small ZIP file. It is free and safe-checked.</p></div><div class="step"><i>3</i><h3>Upload to Claude</h3><p>Drop it into Claude's settings, then ask in plain English.</p></div></section>
<section id="packsec"><h2>Starter packs <em>by role</em></h2><p class="lead">A hand-picked bundle of 5 to 8 skills for your kind of work.</p><div id="packs" class="tiles"></div></section>
<section><h2 id="rt">Skills</h2><div id="results" class="grid"></div></section>
<dialog id="dlg"></dialog>'''
    open(os.path.join(SITE, "index.html"), "w").write(page("skillworld: world's best skills", home, '<script src="app.js"></script><script>home()</script>'))
    inst = open(os.path.join(ROOT, "INSTALL.md")).read()
    open(os.path.join(SITE, "install.html"), "w").write(page("How to install a skill in Claude", f'<article class="doc">{md(inst)}</article>'))
    open(os.path.join(SITE, "leaderboard.html"), "w").write(page("Leaderboard", '<h1 class="ph">Leaderboard</h1><p class="lead">Top 15 per category. ✅ = in the final set. Scores are out of 100 (<a href="'+REPO+'/blob/main/METHODOLOGY.md">how we score</a>).</p><div id="lb"></div>', '<script src="app.js"></script><script>board()</script>'))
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

CSS = """:root{--ink:#16132b;--mut:#625f7a;--line:#e7e4f3;--card:#fff;--v:#6d4aff;--p:#ff4fa3;--o:#ff9a3c;--c:#19c3b1}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:16px/1.6 Inter,system-ui,-apple-system,Segoe UI,sans-serif;color:var(--ink);background:#faf9ff;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0 0 auto 0;height:720px;z-index:-1;overflow:hidden;background:radial-gradient(900px 420px at 15% -5%,#7b5cff55,transparent 70%),radial-gradient(700px 420px at 90% 0%,#ff4fa355,transparent 70%),radial-gradient(600px 400px at 60% 40%,#19c3b122,transparent 70%),linear-gradient(#f3f0ff,#faf9ff)}
.bg:after{content:"";position:absolute;inset:0;background-image:radial-gradient(#6d4aff22 1px,transparent 1.4px);background-size:26px 26px;mask-image:linear-gradient(#000,transparent 85%)}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;padding:12px 28px;position:sticky;top:0;z-index:5;backdrop-filter:blur(14px);background:#faf9ffcc;border-bottom:1px solid #e7e4f3aa}
.logo{font:800 1.35rem Fraunces,Georgia,serif;color:var(--ink);text-decoration:none;letter-spacing:-.02em}.mark{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,var(--v),var(--p));color:#fff;font-size:1rem;margin-right:6px;vertical-align:2px;box-shadow:0 6px 16px #6d4aff55}
nav a{margin-left:6px;color:var(--mut);text-decoration:none;font-weight:500;padding:8px 13px;border-radius:99px;transition:.2s}nav a:hover{background:#6d4aff14;color:var(--v)}nav a.gh{background:var(--ink);color:#fff}nav a.gh:hover{background:var(--v);color:#fff}
main{max-width:1120px;margin:0 auto;padding:10px 24px 40px}
h1,h2,h3{font-family:Fraunces,Georgia,serif;letter-spacing:-.02em}h2{font-size:1.9rem;margin:3.2rem 0 .3rem}h2 em{font-style:italic;background:linear-gradient(90deg,var(--v),var(--p));-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{color:var(--mut);margin:.2rem 0 1.2rem}.ph{font-size:2.6rem;margin:2rem 0 .2rem}
.hero{text-align:center;padding:54px 0 10px}.pill{display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:99px;background:#fff;border:1px solid var(--line);font-size:.85rem;font-weight:600;color:var(--mut);box-shadow:0 4px 14px #6d4aff14}.dot{width:8px;height:8px;border-radius:50%;background:#22c55e;box-shadow:0 0 0 4px #22c55e30;animation:pulse 2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 8px #22c55e00}}
.hero h1{font-size:clamp(2.3rem,6vw,4.1rem);line-height:1.06;font-weight:800;margin:20px 0 16px}.grad{background:linear-gradient(95deg,var(--v),var(--p) 55%,var(--o));-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{max-width:620px;margin:0 auto 26px;font-size:1.12rem;color:var(--mut)}
.searchbox{position:relative;max-width:680px;margin:0 auto}.mag{position:absolute;left:20px;top:50%;transform:translateY(-54%);font-size:1.7rem;color:var(--v)}
.hero input[type=search]{width:100%;padding:19px 22px 19px 56px;font:500 1.05rem Inter,system-ui,sans-serif;color:var(--ink);border:2px solid transparent;border-radius:18px;background:#fff;box-shadow:0 18px 50px #6d4aff2e,0 2px 6px #0001;outline:none;transition:.2s}.hero input[type=search]:focus{border-color:var(--v);box-shadow:0 18px 60px #6d4aff48}
.chips{margin-top:16px;display:flex;gap:8px;justify-content:center;flex-wrap:wrap;align-items:center;color:var(--mut);font-size:.9rem}.chips button{font:600 .85rem Inter,system-ui,sans-serif;border:1px solid var(--line);background:#fff;color:var(--ink);padding:6px 14px;border-radius:99px;cursor:pointer;transition:.2s}.chips button:hover{background:var(--v);color:#fff;border-color:var(--v);transform:translateY(-2px)}
.chk{display:block;margin-top:14px;color:var(--mut);font-size:.88rem}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:44px auto 0;max-width:820px}.stats div{background:#ffffffcc;border:1px solid var(--line);border-radius:18px;padding:16px 10px;backdrop-filter:blur(6px)}.stats b{display:block;font:800 2rem Fraunces,serif;background:linear-gradient(135deg,var(--v),var(--p));-webkit-background-clip:text;background-clip:text;color:transparent}.stats span{font-size:.82rem;color:var(--mut);font-weight:500}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:50px}.step{background:#fff;border:1px solid var(--line);border-radius:22px;padding:24px;position:relative;overflow:hidden}.step:before{content:"";position:absolute;right:-30px;top:-30px;width:110px;height:110px;border-radius:50%;background:linear-gradient(135deg,#6d4aff22,#ff4fa322)}
.step i{display:grid;place-items:center;width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,var(--v),var(--p));color:#fff;font:800 1.1rem Fraunces,serif;font-style:normal;box-shadow:0 8px 18px #6d4aff44}.step h3{margin:14px 0 4px;font-size:1.25rem}.step p{margin:0;color:var(--mut);font-size:.95rem}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px}
.tile{--h:260;text-align:left;cursor:pointer;font:inherit;color:inherit;border:0;border-radius:22px;padding:20px 18px;background:linear-gradient(150deg,hsl(var(--h) 90% 96%),hsl(calc(var(--h) + 30) 90% 90%));position:relative;overflow:hidden;transition:.25s;box-shadow:0 1px 0 #fff inset,0 4px 14px hsl(var(--h) 60% 50% / .12)}
.tile:hover{transform:translateY(-6px) rotate(-.6deg);box-shadow:0 18px 34px hsl(var(--h) 70% 50% / .28)}.tile .ic{font-size:2rem;display:block;margin-bottom:10px;filter:drop-shadow(0 4px 6px #0002)}.tile b{display:block;font:800 1.15rem Fraunces,serif}.tile span{color:#4b4866;font-size:.86rem;display:block;margin-top:2px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{--h:260;text-align:left;cursor:pointer;font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:20px;padding:18px 18px 16px;position:relative;overflow:hidden;transition:.25s}
.card:before{content:"";position:absolute;left:0;top:0;right:0;height:5px;background:linear-gradient(90deg,hsl(var(--h) 85% 58%),hsl(calc(var(--h) + 50) 90% 62%))}
.card:hover{transform:translateY(-5px);box-shadow:0 18px 38px hsl(var(--h) 70% 45% / .2);border-color:hsl(var(--h) 80% 75%)}
.card h3{margin:4px 0 6px;font-size:1.08rem;font-family:Inter,system-ui,sans-serif;font-weight:700;letter-spacing:-.01em;display:flex;align-items:center;gap:8px}.card .ci{display:grid;place-items:center;width:30px;height:30px;border-radius:9px;background:hsl(var(--h) 90% 94%);font-size:1rem}.card p{margin:.2rem 0 .5rem;color:var(--mut);font-size:.92rem}
.badge{display:inline-block;font-size:.74rem;font-weight:600;padding:3px 10px;border-radius:99px;background:#f0eefb;color:#55527a;margin:6px 6px 0 0}.score{background:linear-gradient(135deg,#d9f99d,#86efac);color:#14532d}
dialog{max-width:660px;width:92%;border:none;border-radius:26px;padding:30px;box-shadow:0 30px 90px #1b0f5a55;background:#fff;color:var(--ink);animation:pop .25s}dialog::backdrop{background:#16132b99;backdrop-filter:blur(5px)}@keyframes pop{from{transform:translateY(14px) scale(.97);opacity:0}}
dialog h2{margin:0 0 6px}dialog a{color:var(--v)}
.btn{display:inline-block;background:linear-gradient(135deg,var(--v),var(--p));color:#fff!important;padding:12px 20px;border-radius:13px;text-decoration:none;font:700 .95rem Inter,system-ui,sans-serif;border:0;cursor:pointer;box-shadow:0 10px 24px #6d4aff48;transition:.2s}.btn:hover{transform:translateY(-2px);box-shadow:0 14px 30px #6d4aff66}
.btn.alt{background:#f0eefb;color:var(--ink)!important;box-shadow:none}pre.try{white-space:pre-wrap;background:#16132b;color:#e8e4ff;padding:16px;border-radius:14px;margin:8px 0;font:.9rem/1.5 ui-monospace,Menlo,monospace}
.doc{max-width:740px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:26px;padding:12px 38px 30px;box-shadow:0 18px 50px #6d4aff14}.doc h1{font-size:2.3rem;background:linear-gradient(95deg,var(--v),var(--p));-webkit-background-clip:text;background-clip:text;color:transparent}.doc a{color:var(--v)}
code{background:#f0eefb;color:#4a2fd1;padding:2px 7px;border-radius:7px;font-size:.9em}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;font-size:.92rem}
details{margin:10px 0;background:#fff;border:1px solid var(--line);border-radius:16px;padding:6px 18px}details[open]{box-shadow:0 10px 30px #6d4aff14}summary{cursor:pointer;font-weight:700;padding:10px 0}
footer{text-align:center;color:var(--mut);padding:40px 10px 50px;font-size:.88rem;border-top:1px solid var(--line);margin-top:30px;background:#fff}.fine{margin-top:4px;font-size:.8rem;opacity:.8}
@media(max-width:640px){header{padding:10px 14px}nav a{padding:6px 9px;margin:0}main{padding:6px 16px 30px}.doc{padding:6px 20px 20px}}"""

JS = r"""let D=null;
const $=s=>document.querySelector(s),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
async function load(){if(!D){D=await (await fetch('data.json')).json();$('#foot').textContent=D.footer}return D}
const SYN={contract:'nda agreement legal privacy',contracts:'nda agreement legal',resume:'resume cv portfolio career job',cv:'resume portfolio career',lawyer:'legal nda privacy',website:'landing page site seo',ads:'ad advertising creative',slides:'pptx presentation deck powerpoint',excel:'xlsx spreadsheet',word:'docx document',teacher:'syllabus lesson course',job:'career resume offer portfolio'};
const hue=t=>{let h=0;for(const c of t)h=(h*31+c.charCodeAt(0))%360;return h};
const PI={Founder:'🚀',Marketer:'📣',Writer:'✍️',Designer:'🎨',Developer:'💻','Product Manager':'🧭',Teacher:'🍎',Researcher:'🔬','Lawyer & Finance':'⚖️','Job Seeker':'💼'};
const IC=[['market','📣'],['seo','🔎'],['design','🎨'],['writ','✍️'],['doc','📄'],['legal','⚖️'],['financ','💰'],['educ','🎓'],['teach','🍎'],['research','🔬'],['data','📊'],['product','🧭'],['sales','🤝'],['career','💼'],['video','🎬'],['image','🖼️'],['slide','📽️'],['present','📽️'],['game','🎮'],['security','🛡️'],['devops','☁️'],['agent','🤖'],['code','💻'],['health','🩺'],['science','🧪']];
const ico=t=>{t=t.toLowerCase();for(const[k,v]of IC)if(t.includes(k))return v;return '✦'};
const hay=s=>(s.name+' '+s.one_liner+' '+s.who+' '+s.try_this+' '+s.desc+' '+s.vertical_title).toLowerCase().split(/[^a-z0-9]+/);
function expand(t){return t.map(w=>w+' '+(SYN[w]||''))}
async function home(){await load();const q=$('#q'),ben=$('#ben');
 $('#packs').innerHTML=D.packs.map((p,i)=>`<button class="tile" style="--h:${hue(p.name)}" data-p="${i}"><span class="ic">${PI[p.name]||'✨'}</span><b>${esc(p.name)}</b><span>${esc(p.forr)}</span></button>`).join('');
 $('#chips').onclick=e=>{if(e.target.tagName==='BUTTON'){q.value=e.target.textContent;run();$('#rt').scrollIntoView({behavior:'smooth'})}};
 const run=()=>{const t=q.value.toLowerCase().split(/\s+/).filter(Boolean);
  let r=D.skills.filter(s=>(!ben.checked||s.level!=='engineer')&&(h=>expand(t).every(w=>w.trim().split(' ').some(x=>h.some(k=>k.startsWith(x)))))(hay(s)));
  $('#rt').textContent=t.length?`${r.length} skill${r.length==1?'':'s'} found`:'Top skills';
  $('#results').innerHTML=r.slice(0,60).map(s=>`<button class="card" style="--h:${hue(s.vertical_title)}" data-s="${esc(s.name)}"><h3><span class="ci">${ico(s.vertical_title)}</span>${esc(s.name)}</h3><p>${esc(s.one_liner)}</p><span class="badge score">${s.score}</span><span class="badge">${esc(s.vertical_title)}</span></button>`).join('')||'<p>Nothing found. Try a simpler word.</p>'};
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
