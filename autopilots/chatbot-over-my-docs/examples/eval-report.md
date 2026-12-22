# Test report (example)

Model: llama3.1:latest on a local Ollama server, temperature 0. Document text stayed on this computer.

| Score | Count | Percent |
|---|---|---|
| Answer accuracy | 23/23 | 100% |
| Citation rate (answerable questions citing the expected file) | 20/20 | 100% |

Missed question ids: none.

Quoting mode (no model): accuracy 20/23 (87%), citation rate 19/20 (95%), missed q17, q21, q22.

How to read this: the handbook is 12 short sections and the questions are close to its wording, so 100% says little about a large or messy set. A phrase match also does not prove the rest of an answer is right; read eval-results.jsonl.

Run again: `CHATBOT_MODEL=llama3.1:latest python3 evaluate.py`
