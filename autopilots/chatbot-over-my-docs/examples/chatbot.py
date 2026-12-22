"""Ask a question about the doc-*.md files next to this script. Standard library only.
  python3 chatbot.py "How many leave days do I get?"
Without CHATBOT_MODEL it quotes the best passage. With CHATBOT_MODEL=<name> it asks that model on a local Ollama server."""
import collections, glob, json, math, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REFUSAL = "That is not in the documents."
STOP = set("a an and are be before do does for from get give how i if in is it many may me much my of on or our per the there to what when where which who will with you your".split())

def words(s):
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP]

def passages():
    out = []
    for path in sorted(glob.glob(os.path.join(HERE, "doc-*.md"))):
        for part in re.split(r"^## ", open(path, encoding="utf-8").read(), flags=re.M)[1:]:
            out.append((os.path.basename(path), part.strip()))
    return out

def search(question, k=3):
    ps = passages(); docs = [collections.Counter(words(t)) for _, t in ps]
    avg = sum(sum(d.values()) for d in docs) / len(docs)
    df = collections.Counter(w for d in docs for w in d)
    def score(d):
        return sum(math.log(1 + (len(docs) - df[w] + .5) / (df[w] + .5)) * d[w] * 2.2 / (d[w] + 1.2 * (.25 + .75 * sum(d.values()) / avg)) for w in set(words(question)) if d[w])
    ranked = sorted(((score(d), p) for d, p in zip(docs, ps)), key=lambda x: -x[0])
    return [p for s, p in ranked[:k] if s > 0]

def answer(question):
    found = search(question)
    if not found: return REFUSAL
    model = os.environ.get("CHATBOT_MODEL")
    if not model:
        return f"Quoting the closest passage: {' '.join(found[0][1].split())}\nSource: {found[0][0]}"
    prompt = open(os.path.join(HERE, "answer-prompt.md"), encoding="utf-8").read()
    prompt += "".join(f"\n[{name}]\n{text}\n" for name, text in found) + f"\nQuestion: {question}\n"
    body = {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0, "seed": 1}}
    req = urllib.request.Request("http://localhost:11434/api/generate", json.dumps(body).encode(), {"Content-Type": "application/json"})
    text = json.load(urllib.request.urlopen(req, timeout=300))["response"].strip()
    cited = [n for n, _ in found if n in text.split("SOURCE:")[-1]] if "SOURCE:" in text else []
    if "NOT IN THE DOCUMENTS" in text.upper() or not cited: return REFUSAL   # never show an answer without a checked source
    return f"{text.rsplit('SOURCE:', 1)[0].strip()}\nSource: {cited[0]}"

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit('usage: python3 chatbot.py "your question"')
    print(answer(" ".join(sys.argv[1:])))
