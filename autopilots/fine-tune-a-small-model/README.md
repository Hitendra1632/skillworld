# Fine-tune a small model

Check that training is the right fix, prepare clean data and a fair test, then compare the model before and after.

**For:** developer · **Time:** 2 hours · **Needs:** code execution, example inputs and answers, a GPU for the training run

## Steps

1. **finetuning-method-selection** (wshobson): Decide whether to fine-tune, and how.
2. **eval-harness-first** (wshobson): Set aside the test examples and write the grader.
3. **dataset-curation** (wshobson): Format the training data with no test items in it.
4. **eval-harness-first** (wshobson): Score the untrained model on the test set.
5. **lora-qlora-recipes** (wshobson): Write the training script and run it after a yes.
6. **dataset-curation** (wshobson): Score the tuned model on the same test and write the model card.

## Works better connected (optional)

- **Hugging Face**: Reads your datasets and base model details, and can keep the result private there. Without it: Uses the files you attach and keeps the model on your computer.
- **A GPU provider**: Runs the training on a rented GPU. Without it: Gives you train.py and the command to run on a machine you choose.

## Done when

Every check must hold before the job counts as done:

- `method-explained`: method-choice.md says why prompting or document search is not enough (or is), names the method and base model, and ends with a 'Decision:' line. Check it by: open the file
- `no-leakage`: Unless method-choice.md ends 'Decision: do not fine-tune': split_check.py reports zero shared normalized input hashes between train.jsonl and eval-set.jsonl. Check it by: run split_check.py
- `data-parses`: Unless method-choice.md ends 'Decision: do not fine-tune': Every line of train.jsonl and eval-set.jsonl is valid JSON with a non-empty input and expected answer, and eval-set.jsonl has at least 30 lines. Check it by: parse both files and count
- `baseline-scored`: Unless method-choice.md ends 'Decision: do not fine-tune': baseline.md gives a score that equals grade.py run on baseline-predictions.jsonl, with the SHA-256 of eval-set.jsonl. Check it by: run grade.py and shasum -a 256
- `tuned-scored`: Unless method-choice.md ends 'Decision: do not fine-tune': model-card.md gives a tuned score that equals grade.py run on tuned-predictions.jsonl, on an eval-set.jsonl with the same SHA-256 as the baseline. Check it by: run grade.py and compare the hash
- `model-card-complete`: Unless method-choice.md ends 'Decision: do not fine-tune': model-card.md exists and states base model, licence, data source, row counts, training settings, both scores and limits. Check it by: open the file and look for each item
- `paid-and-upload-consent`: Unless method-choice.md ends 'Decision: do not fine-tune': model-card.md says for each paid machine and upload that the person said yes, or says none was used. Check it by: compare with the chat and the provider's job list

## Try it

> Run the fine-tune-a-small-model autopilot for: <what the model should do better>
