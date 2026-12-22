#!/usr/bin/env python3
"""Skill Scout matcher. Reads the local index and prints at most ONE match as small JSON.

  python3 find.py "make a pitch deck for my startup"
  -> {"match": {"name": "...", "kind": "autopilot", "confidence": 0.82, "one_liner": "...", ...}}   or   {"match": null}

Plain keyword / BM25 matching over each entry's triggers and one-liner. It never loads the index into a conversation:
only the single result is printed. Standard library only.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.environ.get("SCOUT_INDEX") or os.path.join(HERE, "..", "index", "scout-index.json")
STOP = set("a an the to my our for of and in on with i me we you want need get make use using please can could would should do does is it this that "
           "some any how what who why when where from into about up out be are was were have has had just now then also quick quickly little bit new add here there again more less shorter longer older "
           "help write create build plan".split())
SYN = {"slides": "pptx presentation deck powerpoint", "slide": "pptx presentation deck powerpoint", "deck": "pptx presentation slides",
       "presentation": "pptx slides deck", "powerpoint": "pptx slides deck", "spreadsheet": "xlsx excel csv", "excel": "xlsx spreadsheet",
       "word": "docx document", "pdf": "pdf", "resume": "cv career portfolio", "cv": "resume career portfolio", "seo": "search ranking",
       "ranking": "seo search", "contract": "nda agreement legal", "nda": "contract agreement legal", "proposal": "pitch offer client",
       "investor": "investors funding startup metrics", "investors": "investor funding startup", "launch": "launch release announce",
       "tweet": "social post", "linkedin": "social post", "post": "social copywriting", "blog": "article content", "article": "content blog writing",
       "essay": "writing paper", "paper": "research literature", "thesis": "research paper literature", "citations": "paper sources literature",
       "audit": "review check analysis", "bug": "debugging fix", "tests": "test testing", "ui": "design interface", "logo": "brand design identity",
       "brand": "branding identity voice", "pricing": "price prices tiers", "price": "pricing tiers", "competitors": "competitive landscape alternatives",
       "competitor": "competitive landscape alternatives", "newsletter": "email copywriting content", "video": "video script editing", "dataset": "data"}


def toks(s):
    return [t for t in re.findall(r"[a-z0-9]+", (s or "").lower().replace("a/b", "ab")) if t not in STOP and len(t) > 1]


def stem(t):
    for suf in ("ing", "ers", "er", "ed", "es", "s"):
        if t.endswith(suf) and len(t) - len(suf) >= 4: return t[: -len(suf)]
    return t


def load(path=None):
    data = json.load(open(path or INDEX))
    docs = []
    for e in data["entries"]:
        name_t = [stem(t) for t in toks(e["name"].replace("-", " "))]
        body_t = [stem(t) for t in toks(" ".join(e["triggers"]) + " " + e["one_liner"])]
        docs.append((e, set(name_t), body_t))
    return data, docs


def find(query, docs, k1=1.4, b=0.75):
    q = []
    for t in toks(query):
        q.append((stem(t), 1.0))
        for x in SYN.get(t, "").split():
            q.append((stem(x), 0.35))
    base = [stem(t) for t in toks(query)]
    if not base: return None
    n = len(docs); avg = sum(len(d[2]) for d in docs) / max(1, n)
    df = {}
    for _, nm, body in docs:
        for t in set(body) | nm: df[t] = df.get(t, 0) + 1
    idf = lambda t: math.log(1 + (n - df.get(t, 0) + 0.5) / (df.get(t, 0) + 0.5))
    known = [t for t in base if df.get(t)]
    if not known: return None
    total_w = sum(idf(t) for t in known)
    best, second = None, 0.0
    for e, nm, body in docs:
        score, got_w, hit = 0.0, 0.0, 0
        for t, w in q:
            tf = body.count(t)
            if t in nm: tf += 3
            if tf == 0: continue
            score += w * idf(t) * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * len(body) / avg))
        for t in set(known):
            if t in nm or t in body: got_w += idf(t); hit += 1
        cover = got_w / total_w
        exact = len(base) == 1 and known[0] in nm
        if cover < 0.5 or (hit < 2 and not exact) or len(known) * 2 <= len(base) and len(base) > 2: continue
        score *= (0.5 + cover) * (1.12 if e["kind"] in ("autopilot", "recipe") else 1.0)  # "recipe" is the old kind name
        if best is None or score > best[0]: second = best[0] if best else 0.0; best = (score, e, cover)
        elif score > second: second = score
    if not best: return None
    score, e, cover = best
    if score < 9.0: return None
    conf = round(min(0.99, 0.35 + 0.25 * cover + 0.4 * (1 - second / score if score else 0) + min(0.2, score / 150)), 2)
    extra = {"connections": e["connections"]} if e.get("connections") else {}
    return {**extra, "name": e["name"], "kind": e["kind"], "confidence": conf, "one_liner": e["one_liner"], "author": e["author"], "license": e["license"],
            "needs": e["needs"], "score": round(score, 1)}


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "usage: find.py \"what the person is doing\""})); return 2
    _, docs = load()
    print(json.dumps({"match": find(" ".join(sys.argv[1:]), docs)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
