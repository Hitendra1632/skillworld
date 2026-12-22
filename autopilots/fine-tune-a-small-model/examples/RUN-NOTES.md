# RUN-NOTES: fine-tune-a-small-model

The app and all messages are made up. The person's choices at both checkpoints are simulated. The baseline is a real run on a local llama3.1:latest (baseline.py, then grade.py).

## done_when checks tested with tools
- method-explained: PASS (method-choice.md names the method and base model and ends with a Decision line).
- no-leakage: PASS (split_check.py: 0 shared hashes; with a test message planted in train.jsonl it exits 1).
- data-parses: PASS (60 and 32 JSON lines with input and answer).
- baseline-scored: PASS (grade.py gives 28/32, as in baseline.md; hash matches shasum).
- tuned-scored: NOT PASSED. Training needs a GPU, which this run did not have. No tuned score exists.
- model-card-complete: NOT PASSED for the same reason (one of the two scores is missing).
- paid-and-upload-consent: PASS (the card says none were used).

## Not tested
train.py was only parsed (torch, transformers, peft and trl are not installed), never run. Hugging Face and GPU provider connections.

## Found while testing
The prompt wording changed the baseline score a lot during setup (44% to 88% on the same test messages). The wording was picked by looking at those messages, so 88% is optimistic. A real run should tune the prompt on separate examples.
