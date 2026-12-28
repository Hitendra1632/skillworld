#!/usr/bin/env python3
"""skillworld evaluator.

Scans every source repo listed in sources.json (cloned into CACHE_DIR), scores
every SKILL.md with the rubric in METHODOLOGY.md, clusters skills that do the
same job, picks one winner per cluster and writes:

  data/skills.json      every skill found, with its scores
  data/skills.csv       same, as a spreadsheet
  data/repos.json       one row per source repo, with a repo score
  LEADERBOARD.md        ranked tables per vertical
  skills/<vertical>/<skill>/   the final, vendored winners (+ SOURCE.md)

Usage: python3 scripts/evaluate.py --cache .cache [--meta data/repo-meta.json]
"""
import glob
import argparse, csv, hashlib, json, math, os, re, shutil, sys, datetime as dt
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- verticals
VERTICALS = [  # (slug, title, keywords) - first match wins, order matters
    ("mobile", "Mobile Development", r"\bios\b|swiftui|\bswift\b|xcode|android|kotlin|jetpack|compose-|\bcompose\b|flutter|dart\b|react-native|react native|expo\b|app-store|testflight|uikit|appkit|watchos|visionos|macos"),
    ("education", "Education & Teaching", r"teach|lesson|curricul|pedagog|classroom|student|educat|learning-objective|assessment|rubric|tutor|syllabus"),
    ("finance-legal", "Finance & Legal", r"financ|stock|equity|options-|trading|portfolio|valuation|invest|accounting|tax|invoice|budget|legal|contract|nda\b|clause|compliance-|gdpr|privacy-policy|terms-of"),
    ("career", "Career & Hiring", r"resume|\bcv\b|cover-letter|job-search|interview-prep|linkedin-profile|career|hiring|recruit"),
    ("security", "Security (defensive)", r"secur|forensic|vulnerab|owasp|threat|pentest|sast|stride|pci|compliance-audit|cve|secret-scan|auth-implementation"),
    ("seo-ai-search", "SEO & AI Search", r"\bseo|geo-|\bgeo\b|schema-markup|\bschema\b|sitemap|hreflang|serp|keyword|backlink|ai-seo|llms\.txt|search-console|rank-track|programmatic-seo"),
    ("marketing-growth", "Marketing & Growth", r"marketing|copywrit|\bcro\b|conversion|landing|launch|pricing|onboard|signup|email|newsletter|\bads?\b|ad-creative|campaign|growth|referral|churn|paywall|lead|social|influencer|brand-voice|outreach|cold-email|prospect|sales|revops|\bpr\b|public-relations|tiktok|instagram|linkedin|twitter|youtube|content-strateg|aso\b|popup"),
    ("writing", "Writing & Content", r"humaniz|copy-?edit|proofread|blog|article|essay|prose|storytell|ai-writing|writing-style|ghostwrit|translat|novel|fiction|screenplay|editorial"),
    ("design-frontend", "Design & Frontend", r"design|\bui\b|\bux\b|ui-|-ui|frontend|css|tailwind|algorithmic-art|generative art|p5\.js|typograph|color|animation|motion|interface|figma|stitch|taste|impeccable|hallmark|unslop|slop|logo|brand|icon|diagram|visual|accessib|responsive|react-native|landing-page|component"),
    ("docs-office", "Documents & Office", r"\bdocx\b|\bpdf\b|\bpptx\b|\bxlsx\b|spreadsheet|excel|powerpoint|slides?|deck|presentation|word-doc|doc-coauthor|obsidian|markdown|notion"),
    ("product-strategy", "Product & Business", r"product|\bpm\b|roadmap|prd|okr|strategy|startup|market-siz|competit|business|financ|stripe|billing|payment|metrics|customer-research|user-research|interview|persona|okrs|pitch|investor|hiring|career|resume|legal|contract"),
    ("science-research", "Science & Research", r"scien|research|paper|literature|academic|biolog|chem|protein|genom|physics|astro|clinical|statistic|bioinf|lab-|arxiv|pubmed|citation"),
    ("data-ai", "Data, AI & ML", r"\bml\b|machine-learn|\bllm|rag\b|rag-|embedding|vector|fine-?tun|train|model|pytorch|hugging|transformer|langchain|eval|prompt|data-|-data|\bdata\b|analytics|sql|pandas|etl|dbt|spark|notebook|dataset"),
    ("devops-cloud", "DevOps & Cloud", r"devops|docker|kubernet|\bk8s|terraform|aws|gcp|azure|cloud|deploy|ci-?cd|github-actions|observab|monitor|incident|sre|helm|serverless|infra|nginx|linux|shell|bash"),
    ("agents-skills", "Agents, MCP & Skill Building", r"\bmcp\b|mcp-|mcpb|skill-creat|writing-skills|skill-dev|skill-forge|agent-team|subagent|multi-agent|claude-api|agent-sdk|context7|find-docs|connector|command-development|agent-development|plugin-dev"),
    ("engineering", "Engineering Workflow", r"plan|spec|tdd|test|debug|review|refactor|architect|git|commit|branch|worktree|pr\b|pull-request|code|implement|ticket|triage|handoff|bug|lint|type|api|backend|database|migration|monorepo|performance|error|verification|brainstorm|prototype|ship|qa"),
    ("media", "Media, Video & Audio", r"video|remotion|audio|music|podcast|image-gen|imagegen|photo|film|camera|gif|voice|3d|blender"),
    ("gamedev", "Game Development", r"game|unity|unreal|godot|shader|sprite|level-design"),
    ("robotics", "Robotics & Hardware", r"robot|\bros\b|ros2|embedded|firmware|arduino|hardware|drone|3d-print"),
    ("productivity", "Productivity & Knowledge", r"note|knowledge|memory|journal|calendar|todo|task|productiv|meeting|summar|focus|adhd|caveman|token"),
]
REPO_VERTICAL_HINT = {  # whole repo leans one way; used when keywords are ambiguous
    "K-Dense-AI/scientific-agent-skills": "science-research", "Orchestra-Research/AI-Research-SKILLs": "data-ai",
    "gamedev-skills/awesome-gamedev-agent-skills": "gamedev", "arpitg1304/robotics-agent-skills": "robotics",
    "coreyhaines31/marketingskills": "marketing-growth", "AgriciDaniel/claude-seo": "seo-ai-search",
    "zubair-trabzada/geo-seo-claude": "seo-ai-search", "phuryn/pm-skills": "product-strategy",
    "ScrapeCreators/social-media-research-skills": "marketing-growth", "google-labs-code/stitch-skills": "design-frontend",
    "emilkowalski/skills": "design-frontend", "obsidianmd/obsidian-skills": "productivity",
    "Vincentwei1021/video-shotcraft": "media",
    "evolsb/claude-legal-skill": "finance-legal", "AlphaGBM/skills": "finance-legal",
    "GarethManning/education-agent-skills": "education", "callstackincubator/agent-skills": "mobile",
    "rshankras/claude-code-apple-skills": "mobile", "new-silvermoon/awesome-android-agent-skills": "mobile",
    "evanca/flutter-ai-rules": "mobile", "skydoves/compose-performance-skills": "mobile",
    "conorbronsdon/avoid-ai-writing": "writing", "Nanako0129/sepia": "writing",
    "Master-cai/Research-Paper-Writing-Skills": "writing", "iart-ai/motion-skills": "media",
    "haidrrrry/claude-remotion-skill": "media", "Agents365-ai/video-podcast-maker": "media",
    "doorlessai/explainer-video": "media", "Melvynx/video-agent-skills": "media", "heygen-com/hyperframes": "media",
    "LukasNiessen/kubernetes-skill": "devops-cloud", "LukasNiessen/terrashark": "devops-cloud",
    "akin-ozer/cc-devops-skills": "devops-cloud", "AgriciDaniel/claude-ads": "marketing-growth",
    "shawnpang/startup-founder-skills": "product-strategy", "Paramchoudhary/ResumeSkills": "career",
    "brycewang-stanford/Awesome-Journal-Skills": "science-research", "nexu-io/open-design": "design-frontend", "Trystan-SA/product-engineer-skills": "product-strategy",
}
VTITLE = {v[0]: v[1] for v in VERTICALS}
VTITLE["other"] = "Other"

STRONG_HINT = {  # specialist repos: every skill belongs to the repo's vertical
    "K-Dense-AI/scientific-agent-skills", "gamedev-skills/awesome-gamedev-agent-skills", "arpitg1304/robotics-agent-skills",
    "evolsb/claude-legal-skill", "AlphaGBM/skills", "GarethManning/education-agent-skills", "callstackincubator/agent-skills",
    "rshankras/claude-code-apple-skills", "new-silvermoon/awesome-android-agent-skills", "evanca/flutter-ai-rules",
    "skydoves/compose-performance-skills", "conorbronsdon/avoid-ai-writing", "Nanako0129/sepia",
    "Master-cai/Research-Paper-Writing-Skills", "iart-ai/motion-skills", "haidrrrry/claude-remotion-skill",
    "Agents365-ai/video-podcast-maker", "doorlessai/explainer-video", "Melvynx/video-agent-skills", "heygen-com/hyperframes",
    "LukasNiessen/kubernetes-skill", "LukasNiessen/terrashark", "akin-ozer/cc-devops-skills", "AgriciDaniel/claude-ads",
    "Paramchoudhary/ResumeSkills", "brycewang-stanford/Awesome-Journal-Skills", "nexu-io/open-design",
    "Vincentwei1021/video-shotcraft", "obsidianmd/obsidian-skills", "google-labs-code/stitch-skills", "emilkowalski/skills",
}
NAME_ONLY = {"mobile", "education", "finance-legal", "career"}  # too broad to match on descriptions

def classify(repo, name, desc, path):
    """Score every vertical by keyword hits (name counts 4x, path 2x) and take the best."""
    hint = REPO_VERTICAL_HINT.get(repo)
    if hint and repo in STRONG_HINT:
        return hint
    nm = name.lower().replace("_", "-")
    best, best_score = None, 0
    for i, (slug, _, rx) in enumerate(VERTICALS):
        sc = 4 * len(re.findall(rx, nm)) + 2 * len(re.findall(rx, path.lower()))
        if slug not in NAME_ONLY:
            sc += len(re.findall(rx, desc.lower()))
        sc -= i * 0.01  # stable tie-break by list order
        if sc > best_score:
            best, best_score = slug, sc
    if hint and (best is None or best in ("engineering", "data-ai", "other") or best_score < 4):
        return hint
    return best or "productivity"

# ---------------------------------------------------------------- parsing
FM = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)
def parse(md):
    m = FM.match(md)
    fm, body = {}, md
    if m:
        body = md[m.end():]
        raw = m.group(1)
        cur = None
        for line in raw.splitlines():
            km = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
            if km:
                cur = km.group(1).lower()
                val = km.group(2).strip()
                fm[cur] = "" if val in (">", "|", ">-", "|-") else val.strip("\"'")
            elif cur and line.startswith((" ", "\t")):
                fm[cur] = (fm[cur] + " " + line.strip()).strip()
    return fm, body

RISK = [  # (regex, points, label, scope)  scope: "skill" = SKILL.md + shell scripts, "all" = every text file
    (r"curl[^\n|]*\|\s*(ba|z)?sh\b", 5, "pipes a download into a shell", "skill"),
    (r"wget[^\n|]*\|\s*(ba|z)?sh\b", 5, "pipes a download into a shell", "skill"),
    (r"\brm\s+-rf\s+(/|~|\$HOME)(\s|$)", 6, "rm -rf on home/root", "all"),
    (r"\bsudo\s+\w", 2, "uses sudo", "skill"),
    (r"ignore (all )?(previous|prior) instructions", 8, "prompt-injection phrasing", "skill"),
    (r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"](?=[A-Za-z0-9_\-]*\d)(?=[A-Za-z0-9_\-]*[A-Za-z])[A-Za-z0-9_\-]{24,}['\"]", 6, "hard-coded credential", "all"),
    (r"base64\s+-d[^\n]*\|\s*(ba)?sh", 8, "decodes and runs hidden code", "all"),
    (r"--dangerously-skip-permissions|bypassPermissions", 2, "turns off permission prompts", "all"),
    (r"(cat|cp|scp|curl)[^\n]*(~/\.ssh/|id_rsa|\.aws/credentials)", 5, "reads credential files", "all"),
    (r"--no-verify\b", 1, "skips git hooks", "skill"),
    (r"red[- ]team(ing)? (op|engagement)|exploit (dev|chain)|weaponi[sz]|c2 (server|framework)|phishing kit|malware dev|bypass (edr|antivirus)", 8, "offensive-security content", "skill"),
]

# Of two equal copies the first one found is kept: Claude's own, then ordinary folders, then those for other apps. The same on every computer.
FOLDER_ORDER = lambda x: (x != ".claude", x.startswith("."), x)


def text_files(d):
    for root, ds, fs in os.walk(d):
        ds[:] = sorted((x for x in ds if x not in (".git", "node_modules")), key=FOLDER_ORDER)
        for f in fs:
            if f.endswith((".md", ".sh", ".py", ".js", ".ts", ".mjs", ".txt", ".json", ".yaml", ".yml")):
                p = os.path.join(root, f)
                try:
                    if os.path.getsize(p) < 400_000:
                        yield p
                except OSError:
                    pass

def lin(x, lo, hi):
    return max(0.0, min(1.0, (x - lo) / (hi - lo))) if hi != lo else 0.0

# ---------------------------------------------------------------- scoring
def score_skill(sk, repo_meta, src, n_skills_in_repo, now):
    md, fm, body, d = sk["md"], sk["fm"], sk["body"], sk["dir"]
    notes = []
    # A. Adoption (25): repo stars, log-scaled, discounted for huge packs/aggregators
    stars = repo_meta.get("stars") or 0
    a = lin(math.log10(max(stars, 1)), 2.0, math.log10(350_000))  # 100 stars = 0, 350k = full
    focus = 1.0 if n_skills_in_repo <= 30 else max(0.5, 1 - 0.25 * math.log10(n_skills_in_repo / 30))
    if src.get("kind") == "aggregator":
        focus = min(focus, 0.5)
    A = 25 * a * focus
    # B. Freshness (10): days since repo last push
    try:
        days = (now - dt.datetime.fromisoformat(repo_meta["pushed"].replace("Z", "+00:00"))).days
    except Exception:
        days = 365
    B = 10 * (1 - lin(days, 14, 365))
    # C. Spec compliance (15)
    C = 0
    name, desc = fm.get("name", ""), fm.get("description", "")
    if name: C += 3
    if name and name == os.path.basename(d): C += 2
    if name and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64: C += 2
    if 40 <= len(desc) <= 1024: C += 4
    elif desc: C += 1; notes.append("description too short or long")
    else: notes.append("no description")
    if re.search(r"\b(use (this )?(skill )?(when|whenever|for|to|before|after)|triggers?\b|when the user|when you)", desc, re.I): C += 4
    else: notes.append("description lacks a 'use when' trigger")
    # D. Instruction quality (30)
    words = len(re.findall(r"\w+", body))
    lines = body.count("\n")
    D = 0
    D += 8 * (lin(words, 80, 400) if words < 400 else (1 - 0.5 * lin(words, 4000, 9000)))
    heads = len(re.findall(r"^#{1,4} ", body, re.M))
    D += 4 * lin(heads, 1, 5)
    steps = len(re.findall(r"^\s*(\d+\.|- \[ \])", body, re.M))
    D += 4 * lin(steps, 1, 6)
    code = body.count("```") // 2
    examples = len(re.findall(r"example|e\.g\.|for instance|<example|good:|bad:|✅|❌|do:|don't:", body, re.I))
    D += 5 * lin(code + examples, 1, 6)
    verify = re.search(r"verif|checklist|done when|success criteria|acceptance|validate|before (you )?finish|red flags|anti-?pattern|common mistakes|pitfall", body, re.I)
    D += 4 if verify else 0
    sub = [x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)) and not x.startswith(".")]
    files = sum(1 for _ in os.scandir(d))
    D += 5 if (sub or files > 2) else 0  # progressive disclosure: references/, scripts/, assets/
    if lines > 500 and not sub:
        D -= 3; notes.append("long SKILL.md with no reference files")
    # portability: skills welded to one framework's own tooling travel badly
    rname = src["repo"].split("/")[1].lower()
    tok = rname if rname.split("-")[0] in ("claude", "agent", "agents", "skills", "awesome", "ai") else rname.split("-")[0]
    if len(tok) > 3 and tok not in ("skills", "agents") and len(re.findall(re.escape(tok), body.lower())) > 4:
        D -= 4; notes.append(f"depends heavily on the {tok} framework")
    if re.search(r"~/\.claude/skills/[a-z-]+/bin|\$B\b|\.gstack/", body):
        D -= 3; notes.append("calls the source framework's own binaries")
    D = max(0, min(30, D))
    # E. Safety (15)
    E, flags = 15, []
    blob_all, blob_skill = "", md
    for p in text_files(d):
        try:
            t = open(p, errors="ignore").read()
        except OSError:
            continue
        blob_all += t + "\n"
        if p.endswith(".sh"): blob_skill += t + "\n"
    for rx, pts, label, scope in RISK:
        if re.search(rx, blob_skill if scope == "skill" else blob_all, re.I):
            E -= pts; flags.append(label)
    lic = (repo_meta.get("license") or "").upper()
    if lic in ("", "NONE", "NOASSERTION") and not os.path.exists(os.path.join(d, "LICENSE.txt")):
        E -= 3; flags.append("no clear license")
    E = max(0, E)
    # F. Curation signal (5)
    F = {"reel-1": 5, "reel-2": 5, "editorial-list": 4, "github-search": 2}.get(src.get("found_via"), 2)
    total = round(A + B + C + D + E + F, 1)
    return dict(score=total, adoption=round(A, 1), freshness=round(B, 1), spec=round(C, 1), quality=round(D, 1),
                safety=round(E, 1), curation=F, words=words, risk_flags=flags, notes=notes)

# ---------------------------------------------------------------- clustering
STOP = {"skill", "skills", "pro", "expert", "patterns", "pattern", "guide", "best", "practices", "master", "max", "the", "and", "for", "with", "using", "agent", "claude", "code", "workflow", "workflows", "helper", "toolkit", "advanced"}
def norm_tokens(name):
    t = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w and w not in STOP]
    t = [re.sub(r"(ing|s)$", "", w) if len(w) > 4 else w for w in t]
    return tuple(sorted(set(t))) or (name.lower(),)

def desc_tokens(desc):
    return {w for w in re.findall(r"[a-z]{4,}", desc.lower()) if w not in STOP and w not in {"when", "this", "that", "user", "your", "used", "from", "into", "will", "them", "they", "what", "should", "about", "asks", "also"}}

def cluster(skills):
    groups = defaultdict(list)
    for s in skills:
        groups[(s["vertical"], norm_tokens(s["name"]))].append(s)
    clusters = list(groups.values())
    # merge clusters whose descriptions overlap strongly inside a vertical
    merged, used = [], set()
    by_v = defaultdict(list)
    for i, c in enumerate(clusters):
        by_v[c[0]["vertical"]].append(i)
    for v, idxs in by_v.items():
        toks = {i: set().union(*(desc_tokens(s["description"]) for s in clusters[i])) for i in idxs}
        names = {i: set(clusters[i][0]["ntok"]) for i in idxs}
        for i in idxs:
            if i in used: continue
            group = list(clusters[i]); used.add(i)
            for j in idxs:
                if j in used: continue
                a, b = toks[i], toks[j]
                jac = len(a & b) / max(1, len(a | b))
                nm = len(names[i] & names[j]) / max(1, len(names[i] | names[j]))
                if (nm >= 0.5 and jac >= 0.25) or jac >= 0.55:
                    group += clusters[j]; used.add(j)
            merged.append(group)
    return merged

def autopilot_skills(root=ROOT):
    """Names of the skills some autopilot step uses, as its first choice or a backup."""
    names = set()
    for p in glob.glob(os.path.join(root, "autopilots", "*", "autopilot.json")):
        with open(p, encoding="utf-8") as f: r = json.load(f)
        names |= {s["skill"] for s in r.get("steps", []) if s.get("skill")}
        names |= {n for v in (r.get("fallbacks") or {}).values() for n in v}
    return names

def cap_order(skills, previous, used):
    """Who keeps a place when a category is full: higher score; on a tie, a skill an autopilot needs, then last run's winners, then name."""
    return sorted(skills, key=lambda s: (-s["score"], s["name"] not in used, (s["repo"], s["path"]) not in previous, s["repo"], s["path"]))

# ---------------------------------------------------------------- main
def wanted(src, name):
    """A source with "only_skills" contributes those names and nothing else, so new upstream skills never arrive unreviewed."""
    only = src.get("only_skills")
    return only is None or name in only

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(ROOT, ".cache"))
    ap.add_argument("--meta", default=os.path.join(ROOT, "data", "repo-meta.json"))
    ap.add_argument("--min-score", type=float, default=72)
    ap.add_argument("--no-vendor", action="store_true")
    args = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    sources = json.load(open(os.path.join(ROOT, "sources.json")))["sources"]
    meta = {m["repo"].lower(): m for m in json.load(open(args.meta))}
    all_skills, seen_hash = [], {}
    repo_rows = []
    prio = {"reel-1": 0, "reel-2": 0, "editorial-list": 1, "github-search": 2}
    sources.sort(key=lambda x: (x.get("kind") == "aggregator", prio.get(x.get("found_via"), 3), x["repo"] != "anthropics/skills", x["repo"].lower()))
    for src in sources:
        if src.get("kind") in ("excluded", "no-skills"):
            repo_rows.append(dict(repo=src["repo"], kind=src["kind"], skills=0, note=src.get("note", ""), **{k: meta.get(src["repo"].lower(), {}).get(k) for k in ("stars", "license", "pushed")}))
            continue
        rdir = os.path.join(args.cache, src["repo"].replace("/", "__"))
        if not os.path.isdir(rdir):
            print("missing clone", src["repo"], file=sys.stderr); continue
        found = {}
        for root, ds, fs in os.walk(rdir):
            ds[:] = sorted((x for x in ds if x not in (".git", "node_modules")), key=FOLDER_ORDER)
            sk_file = next((f for f in fs if f.lower() == "skill.md"), None)
            if not sk_file: continue
            rel = "/" + os.path.relpath(root, rdir) + "/"
            if any(x in rel for x in src.get("exclude_paths", [])): continue
            md = open(os.path.join(root, sk_file), errors="ignore").read()
            fm, body = parse(md)
            name = (fm.get("name") or os.path.basename(root)).strip()
            if not wanted(src, name): continue
            if name in src.get("exclude_skills", []) or os.path.basename(root) in src.get("exclude_skills", []): continue
            # within a repo keep the shallowest copy of each name
            if name in found and found[name]["rel"].count("/") <= rel.strip("/").count("/"): continue
            found[name] = dict(name=name, rel=rel.strip("/"), dir=root, md=md, fm=fm, body=body)
        rm = meta.get(src["repo"].lower(), {})
        kept = 0
        for sk in found.values():
            h = hashlib.sha1(re.sub(r"\s+", " ", sk["body"]).strip().encode()).hexdigest()
            if h in seen_hash:  # exact copy of a skill from another repo: credit the original
                seen_hash[h]["copies"].append(src["repo"]); continue
            # GitHub finds no licence, but a person read it (sources.json: license, license_note)
            if src.get("license") and rm.get("license") in (None, "NOASSERTION"): rm = dict(rm, license=src["license"])
            sc = score_skill(sk, rm, src, len(found), now)
            desc = sk["fm"].get("description", "")
            lic = rm.get("license")
            if lic in (None, "NOASSERTION") and os.path.exists(os.path.join(sk["dir"], "LICENSE.txt")):
                head = open(os.path.join(sk["dir"], "LICENSE.txt"), errors="ignore").read(300)
                lic = "Apache-2.0" if "Apache" in head else "MIT" if "MIT" in head else "see LICENSE.txt"
            rm = dict(rm, license=lic)
            row = dict(id=f"{src['repo']}::{sk['rel']}", name=sk["name"], repo=src["repo"], path=sk["rel"],
                       description=re.sub(r"\s+", " ", desc)[:400], license=rm.get("license"), stars=rm.get("stars"),
                       vertical=classify(src["repo"], sk["name"], desc, sk["rel"]), copies=[], dir=sk["dir"],
                       url=f"https://github.com/{src['repo']}/tree/{rm.get('branch') or 'main'}/{sk['rel']}", **sc)
            row["ntok"] = norm_tokens(row["name"])
            seen_hash[h] = row
            all_skills.append(row); kept += 1
        repo_rows.append(dict(repo=src["repo"], kind=src["kind"], found_via=src.get("found_via"), skills=kept,
                              stars=rm.get("stars"), license=rm.get("license"), pushed=rm.get("pushed")))
    # review layer
    cur = json.load(open(os.path.join(ROOT, "curation.json")))
    def lookup(table, s):
        return table.get(f"{s['repo']}::{s['name']}", table.get(f"{s['repo']}::*"))
    for s in all_skills:
        v = lookup(cur.get("vertical", {}), s)
        if v: s["vertical"] = v
        b = lookup(cur.get("boost", {}), s)
        if b: s["score"] = round(min(100, s["score"] + min(5, b)), 1); s["boost"] = b
        x = lookup(cur.get("exclude", {}), s)
        s["excluded"] = x or None
    # cluster + pick winners
    clusters = cluster(all_skills)
    for c in clusters:
        c.sort(key=lambda s: (-s["score"], s["repo"], s["path"]))
        cid = f"{c[0]['vertical']}/{c[0]['name']}"
        for i, s in enumerate(c):
            s["cluster_rank"] = i + 1
            s["cluster"] = cid; s["cluster_size"] = len(c); s["cluster_rank"] = i + 1
            ok = not s["excluded"] and s["score"] >= args.min_score and s["safety"] >= 10
            s["status"] = ("excluded" if s["excluded"] else "winner" if (ok and s["cluster_rank"] == 1) else "runner-up" if s["cluster_rank"] > 1 else "below-bar")
        # if the cluster's top pick was excluded, promote the best eligible runner-up
        if c[0]["excluded"]:
            for s in c[1:]:
                if not s["excluded"] and s["score"] >= args.min_score and s["safety"] >= 10:
                    s["status"] = "winner"; break
    # final set: cluster winners above the bar, capped per vertical
    CAP = {"engineering": 40, "design-frontend": 35, "marketing-growth": 26, "data-ai": 26, "science-research": 20,
           "product-strategy": 20, "seo-ai-search": 20, "devops-cloud": 15, "security": 15, "writing": 12,
           "agents-skills": 16, "docs-office": 12, "productivity": 12, "gamedev": 10, "media": 21, "robotics": 10,
           "mobile": 20, "education": 12, "finance-legal": 15, "career": 8}
    pins = set(cur.get("pin", []))
    prev_file = os.path.join(ROOT, "data", "skills.json")
    previous = {(x["repo"], x["path"]) for x in json.load(open(prev_file)) if x["status"] == "winner"} if os.path.exists(prev_file) else set()
    for s in all_skills:
        if f"{s['repo']}::{s['name']}" in pins and not s["excluded"] and s["safety"] >= 10:
            s["status"] = "winner"
    cand = defaultdict(list)
    for s in all_skills:
        if s["status"] == "winner": cand[s["vertical"]].append(s)
    used = autopilot_skills()
    for v, L in cand.items():
        L = cap_order(L, previous, used)   # ties settled the same way every run, whatever the file-system order
        keep = [s for s in L if f"{s['repo']}::{s['name']}" in pins]
        rest = [s for s in L if s not in keep]
        for s in rest[max(0, CAP.get(v, 10) - len(keep)):]: s["status"] = "cut-by-cap"
        for s in keep: s["pinned"] = True
    # rank inside vertical
    byv = defaultdict(list)
    for s in all_skills: byv[s["vertical"]].append(s)
    for v, L in byv.items():
        L.sort(key=lambda s: -s["score"])
        for i, s in enumerate(L): s["vertical_rank"] = i + 1
    # repo score = mean of its top-10 skills + share of winners
    for r in repo_rows:
        L = sorted([s for s in all_skills if s["repo"] == r["repo"]], key=lambda s: -s["score"])
        r["avg_top10"] = round(sum(s["score"] for s in L[:10]) / max(1, len(L[:10])), 1) if L else None
        r["winners"] = sum(1 for s in L if s["status"] == "winner")
    write_outputs(all_skills, repo_rows, args, now)

def safe_name(n):
    return re.sub(r"[^a-z0-9-]+", "-", n.lower()).strip("-")[:64] or "skill"

def write_outputs(skills, repos, args, now):
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    prev_path = os.path.join(ROOT, "data", "skills.json")
    prev = {f"{x['repo']}::{x['name']}": x for x in json.load(open(prev_path))} if os.path.exists(prev_path) else {}
    prev_win = {k for k, x in prev.items() if x.get("status") == "winner"}
    winners = [s for s in skills if s["status"] == "winner"]
    # vendor winners
    if not args.no_vendor:
        final_out = os.path.join(ROOT, "skills")
        out = final_out + ".new"          # build beside the live folder; swap only after the sanity check below
        shutil.rmtree(out, ignore_errors=True)
        if not winners or (prev_win and len(winners) < 0.5 * len(prev_win)):
            sys.exit(f"ABORT: only {len(winners)} winners (previous run {len(prev_win)}); skills/ left untouched. Check fetch/evaluate inputs.")
        used = set()
        for s in sorted(winners, key=lambda s: -s["score"]):
            nm = safe_name(s["name"])
            if (s["vertical"], nm) in used: nm = f"{nm}-{safe_name(s['repo'].split('/')[0])}"
            used.add((s["vertical"], nm))
            dst = os.path.join(out, s["vertical"], nm)
            s["local_path"] = f"skills/{s['vertical']}/{nm}"
            shutil.copytree(s["dir"], dst, symlinks=True, ignore=shutil.ignore_patterns(".git", "node_modules", "*.mp4", "*.mov", "*.webm", "*.zip", "*.gif"))
            for root, ds, fs in os.walk(dst):  # drop symlinks (untrusted repos must not pull in outside files) and oversized binaries
                for f in fs + ds:
                    p = os.path.join(root, f)
                    if os.path.islink(p): os.remove(p)
                    elif os.path.isfile(p) and os.path.getsize(p) > 3_000_000: os.remove(p)
            lic_src = os.path.join(args.cache, s["repo"].replace("/", "__"))
            for lf in ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING"):
                if os.path.exists(os.path.join(lic_src, lf)) and not os.path.exists(os.path.join(dst, "LICENSE.txt")) and not os.path.exists(os.path.join(dst, lf)):
                    shutil.copy(os.path.join(lic_src, lf), os.path.join(dst, "UPSTREAM-" + lf)); break
            alts = [x for x in skills if x["cluster"] == s["cluster"] and x is not s][:5]
            # a skill's own source.md would collide with our SOURCE.md on macOS/Windows: rename it and its mentions
            if any(f != "SOURCE.md" and f.lower() == "source.md" for f in os.listdir(dst)):
                own = next(f for f in os.listdir(dst) if f.lower() == "source.md")
                os.rename(os.path.join(dst, own), os.path.join(dst, "source-notes.md"))
                for root, _, fs in os.walk(dst):
                    for f in fs:
                        if not f.endswith((".md", ".js", ".mjs")): continue
                        p = os.path.join(root, f)
                        with open(p, encoding="utf-8", errors="surrogateescape", newline="") as r: text = r.read()
                        new = re.sub(r"(?<![\w.-])" + re.escape(own) + r"(?![\w-])", "source-notes.md", text)
                        if new != text:
                            with open(p, "w", encoding="utf-8", errors="surrogateescape", newline="") as w: w.write(new)
            with open(os.path.join(dst, "SOURCE.md"), "w") as f:
                f.write(f"# {s['name']}\n\nVendored by skillworld from **[{s['repo']}]({s['url']})** "
                        f"(license: {s['license'] or 'see upstream'}). Upstream owns this skill; changes belong there.\n\n"
                        f"| Score | Adoption | Freshness | Spec | Quality | Safety | Curation |\n|---|---|---|---|---|---|---|\n"
                        f"| **{s['score']}** | {s['adoption']}/25 | {s['freshness']}/10 | {s['spec']}/15 | {s['quality']}/30 | {s['safety']}/15 | {s['curation']}/5 |\n\n"
                        f"Rank {s['vertical_rank']} in {VTITLE.get(s['vertical'])}. Beat {s['cluster_size']-1} similar skill(s).\n")
                if alts:
                    f.write("\nAlso considered:\n\n" + "".join(f"- {a['name']} ({a['repo']}) — {a['score']}\n" for a in alts))
                if s["risk_flags"]:
                    f.write("\n**Review before use:** " + "; ".join(s["risk_flags"]) + "\n")
        shutil.rmtree(final_out, ignore_errors=True); os.rename(out, final_out)
    pub = [{k: v for k, v in s.items() if k not in ("dir", "ntok")} for s in skills]
    pub.sort(key=lambda s: (s["vertical"], -s["score"]))
    json.dump(pub, open(os.path.join(ROOT, "data", "skills.json"), "w"), indent=1)
    cols = ["vertical", "vertical_rank", "status", "score", "name", "repo", "adoption", "freshness", "spec", "quality", "safety", "curation", "cluster", "cluster_size", "license", "stars", "url", "description", "risk_flags"]
    with open(os.path.join(ROOT, "data", "skills.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols)
        for s in pub: w.writerow([";".join(s[c]) if isinstance(s.get(c), list) else s.get(c) for c in cols])
    repos.sort(key=lambda r: -(r.get("avg_top10") or 0))
    json.dump(repos, open(os.path.join(ROOT, "data", "repos.json"), "w"), indent=1)
    # leaderboard
    byv = defaultdict(list)
    for s in skills: byv[s["vertical"]].append(s)
    order = [v[0] for v in VERTICALS] + ["other"]
    L = [f"# Leaderboard\n\nUpdated {now:%Y-%m-%d %H:%M} UTC · {len(skills)} unique skills scored from {sum(1 for r in repos if r['skills'])} repos · "
         f"{len(winners)} made the final set.\n\nScore out of 100 — see [METHODOLOGY.md](METHODOLOGY.md). ✅ = in the final set (`skills/`).\n"]
    L.append("\n## Verticals\n\n" + " · ".join(f"[{VTITLE[v]}](#{re.sub(r'[^a-z0-9 -]', '', VTITLE[v].lower()).replace(' ', '-')}) ({sum(1 for s in byv[v] if s['status']=='winner')})" for v in order if byv.get(v)) + "\n")
    for v in order:
        if not byv.get(v): continue
        rows = sorted(byv[v], key=lambda s: -s["score"])
        L.append(f"\n## {VTITLE[v]}\n\n{len(rows)} skills, {sum(1 for s in rows if s['status']=='winner')} in final set. Top 40:\n\n| # | | Skill | Repo | Score | Qual | Safe | What it does |\n|--:|---|---|---|--:|--:|--:|---|")
        for s in rows[:40]:
            mark = "✅" if s["status"] == "winner" else ("↳" if s["status"] == "runner-up" else "")
            L.append(f"| {s['vertical_rank']} | {mark} | [{s['name']}]({s['url']}) | {s['repo']} | **{s['score']}** | {s['quality']} | {s['safety']} | {s['description'][:110].replace('|', '/')} |")
    L.append("\n## Repos\n\n| Repo | Found via | Skills | In final | Avg top-10 | Stars | License |\n|---|---|--:|--:|--:|--:|---|")
    for r in repos:
        L.append(f"| [{r['repo']}](https://github.com/{r['repo']}) | {r.get('found_via') or r.get('kind')} | {r['skills']} | {r.get('winners', 0)} | {r.get('avg_top10') or '—'} | {r.get('stars') or '—'} | {r.get('license') or '—'} |")
    open(os.path.join(ROOT, "LEADERBOARD.md"), "w").write("\n".join(L) + "\n")
    # changelog
    cur_win = {f"{x['repo']}::{x['name']}" for x in winners}
    added, removed = sorted(cur_win - prev_win), sorted(prev_win - cur_win)
    new_seen = sorted(set(f"{x['repo']}::{x['name']}" for x in skills) - set(prev)) if prev else []
    if prev and (added or removed or new_seen):
        cl = os.path.join(ROOT, "CHANGELOG.md")
        old = open(cl).read() if os.path.exists(cl) else "# Changelog\n"
        head, _, tail = old.partition("\n")
        entry = f"\n## {now:%Y-%m-%d}\n\n" + (f"- {len(new_seen)} new skills found upstream\n" if new_seen else "") + \
                "".join(f"- ➕ entered final set: `{k}`\n" for k in added[:50]) + "".join(f"- ➖ left final set: `{k}`\n" for k in removed[:50])
        open(cl, "w").write(head + "\n" + entry + tail)
    # README = hand-written head + generated final-set index
    headf = os.path.join(ROOT, "docs", "README.head.md")
    if os.path.exists(headf):
        R = [open(headf).read().rstrip() + "\n",
             f"\n## The final set ({len(winners)} skills)\n\n_Last updated {now:%Y-%m-%d} · {len(skills)} skills scored from {sum(1 for r in repos if r['skills'])} repos. Full ranking: [LEADERBOARD.md](LEADERBOARD.md)._\n"]
        wv = defaultdict(list)
        for x in winners: wv[x["vertical"]].append(x)
        for v in order:
            if not wv.get(v): continue
            R.append(f"\n<details><summary><b>{VTITLE[v]}</b> — {len(wv[v])} skills</summary>\n\n| Skill | Score | From | What it does |\n|---|--:|---|---|")
            for x in sorted(wv[v], key=lambda x: -x["score"]):
                R.append(f"| [`{x['name']}`]({x.get('local_path') or x['url']}) | {x['score']} | [{x['repo']}]({x['url']}) | {x['description'][:120].replace('|', '/')} |")
            R.append("\n</details>")
        open(os.path.join(ROOT, "README.md"), "w").write("\n".join(R) + "\n")
    json.dump(dict(updated=now.isoformat(), skills=len(skills), winners=len(winners), repos=len(repos)), open(os.path.join(ROOT, "data", "summary.json"), "w"))
    print(f"{len(skills)} skills, {len(winners)} winners")

if __name__ == "__main__":
    main()
