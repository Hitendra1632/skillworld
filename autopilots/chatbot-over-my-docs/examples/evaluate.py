"""Run every question in eval-set.jsonl through chatbot.answer. Writes eval-results.jsonl and prints the scores."""
import json, chatbot
rows = [json.loads(l) for l in open("eval-set.jsonl")]
res = []
for r in rows:
    a = chatbot.answer(r["question"])
    refused = a == chatbot.REFUSAL
    body, _, src = a.partition("\nSource: ")
    ok = all(m.lower() in body.lower() for m in r["must_contain"]) and not refused if r["answerable"] else refused
    res.append({"id": r["id"], "answer": a, "source": src or None, "correct": ok, "cited_expected": bool(r["answerable"] and src == r["expected_source"])})
open("eval-results.jsonl", "w").write("".join(json.dumps(x) + "\n" for x in res))
n, answerable = len(res), sum(r["answerable"] for r in rows)
c, s = sum(x["correct"] for x in res), sum(x["cited_expected"] for x in res)
print(f"accuracy {c}/{n} = {100*c/n:.0f}%")
print(f"citation rate {s}/{answerable} = {100*s/answerable:.0f}%")
print("missed:", [x["id"] for x in res if not x["correct"]])
