# Test my AI app

Find out how often your AI app is right, and get a test you can repeat after every change.

**For:** developer · **Time:** 90 min · **Needs:** code execution, a way to run your app

## Steps

1. **evaluation-methodology** (wshobson): Read real outputs and group what goes wrong.
2. **eval-harness-first** (wshobson): Write the test questions.
3. **eval-harness-first** (wshobson): Turn the questions into a test that runs.
4. **evaluation-methodology** (wshobson): Compare the AI judge with the person's own marks.
5. **evaluation-methodology** (wshobson): Report the score and what to fix first.

## Works better connected (optional)

- **GitHub**: Reads the code from the repo you name. Without it: Asks you to put the code in a folder, or paste the files.
- **Langfuse or LangSmith**: Reads real past questions and answers. Without it: Asks you to export some into a file, with private details removed.

## Done when

Every check must hold before the job counts as done:

- `test-runs`: python3 run_tests.py runs with one command and exits with a code other than 0 when the score is below the bar. Check it by: run it with a bar above the score, then below
- `set-size`: test-set.jsonl has 50 different questions, or test-report.md says why there are fewer. Check it by: count distinct questions
- `groups-covered`: Every failure group in failure-types.md has at least 3 questions in test-set.jsonl. Check it by: count by failure_group
- `numbers-match`: The score in test-report.md equals a fresh run, or the spread is stated. Check it by: run it again and compare
- `judge-agreement`: judge-check.md gives the agreement as a count, or says the judge is unchecked or that none is used. Check it by: open the file
- `misses-listed`: test-report.md lists every failed question id. Check it by: compare with the run output

## Try it

> Run the test-my-ai-app autopilot.
