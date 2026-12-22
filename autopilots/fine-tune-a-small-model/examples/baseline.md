# Baseline (example)

- Model: llama3.1:latest on a local Ollama server (a compressed copy of Llama 3.1 8B), temperature 0.
- Prompt: the system line in train.jsonl, user text `Message: ... / Label:`.
- Test set: eval-set.jsonl, SHA-256 ac9278e7831080e71bb2fa967958ce0e01baa272951489bc4472a2a75be3e72a
- Score: 28/32 = 88% (`python3 grade.py baseline-predictions.jsonl`). Missed: t04, t08, t27, t32.

The tuned model runs in a different setup, so train.py also scores the base model there (base-gpu-predictions.jsonl). Compare those two. 32 items is a rough test: one item is about 3 points.
