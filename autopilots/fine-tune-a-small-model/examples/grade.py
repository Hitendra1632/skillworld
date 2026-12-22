"""python3 grade.py predictions.jsonl  (lines: {"id":..., "prediction":...}).
Correct when the first line of the reply, without markdown stars, quotes or a full stop, is exactly the expected label."""
import json, sys
gold = {r["id"]: r["expected"] for r in map(json.loads, open("eval-set.jsonl"))}
def label(text):
    return text.strip().split("\n")[0].strip(" *\"'.`").lower()
pred = {r["id"]: label(r["prediction"]) for r in map(json.loads, open(sys.argv[1]))}
right = sum(pred.get(i) == g for i, g in gold.items())
print(f"{right}/{len(gold)} = {100 * right / len(gold):.0f}%")
print("missed:", [i for i, g in gold.items() if pred.get(i) != g])
