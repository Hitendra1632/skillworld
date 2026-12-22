# Model card (example, training not run)

- Base model: meta-llama/Llama-3.1-8B-Instruct. Licence: Llama community licence [to confirm].
- Data: 60 made-up training messages (15 per label), 32 test messages (8 per label), no shared normalized inputs.
- Settings (train.py, planned): QLoRA 4-bit, rank 16, alpha 32, all linear layers, 3 epochs, batch 4, learning rate 2e-4, seed 3407.
- Baseline score: 28/32 = 88% on eval-set.jsonl (SHA-256 ac9278e7831080e71bb2fa967958ce0e01baa272951489bc4472a2a75be3e72a).
- Tuned score: not run. No GPU in this example.
- Intended use: a trial of label routing, not live use.
- Limits: tiny made-up data, English only, one short message at a time, no label for "none of these".
- Paid machines: none used. Uploads: none.

This job is not done: there is no tuned score yet. Run `python3 train.py` on a GPU, then `python3 grade.py tuned-predictions.jsonl`.
