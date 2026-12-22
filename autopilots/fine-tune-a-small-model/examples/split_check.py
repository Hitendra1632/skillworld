"""Fails if any training input also appears in the test set (compared by hash of the normalized text)."""
import hashlib, json, re, sys
h = lambda s: hashlib.sha256(" ".join(re.findall(r"[a-z0-9]+", s.lower())).encode()).hexdigest()
unwrap = lambda s: s.removeprefix("Message: ").removesuffix("\nLabel:")   # compare the message itself, not the prompt around it
train = [unwrap(next(m["content"] for m in json.loads(l)["messages"] if m["role"] == "user")) for l in open("train.jsonl")]
test = [json.loads(l)["input"] for l in open("eval-set.jsonl")]
overlap = {h(x) for x in train} & {h(x) for x in test}
print(f"train {len(train)}, test {len(test)}, shared hashes {len(overlap)}")
sys.exit(1 if overlap else 0)
