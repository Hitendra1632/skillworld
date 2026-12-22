# Method choice (example)

- Task: put each support message into one of four labels.
- Cheaper fix tried: prompting. The untrained model scores 88% with a strict prompt (baseline.md). Document search does not help, because the gap is following a label format and judging border cases, not missing facts.
- Is training worth it: doubtful. There are only 60 examples, far below the usual 1,000. The person chose to run it as a trial anyway (simulated answer).
- Method: supervised fine-tuning with QLoRA.
- Base model: meta-llama/Llama-3.1-8B-Instruct. Licence: Llama community licence [to confirm on the model page].

Decision: fine-tune
