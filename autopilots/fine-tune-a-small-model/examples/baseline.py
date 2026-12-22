"""Scores the untrained model on a local Ollama server. Writes baseline-predictions.jsonl."""
import json, urllib.request
SYSTEM = json.loads(open("train.jsonl").readline())["messages"][0]["content"]
with open("baseline-predictions.jsonl", "w") as out:
    for r in map(json.loads, open("eval-set.jsonl")):
        body = {"model": "llama3.1:latest", "stream": False, "options": {"temperature": 0, "seed": 1},
                "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": f"Message: {r['input']}\nLabel:"}]}
        req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
        text = json.load(urllib.request.urlopen(req, timeout=300))["message"]["content"]
        out.write(json.dumps({"id": r["id"], "prediction": text.strip()}) + "\n")
