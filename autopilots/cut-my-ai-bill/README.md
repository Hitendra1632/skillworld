# Cut my AI bill

See where your AI spending goes and get changes that cut it without making answers worse.

**For:** developer · **Time:** 60 min · **Needs:** code execution, a usage export or your app's logs, the code that calls the model

## Steps

1. **cost-optimization** (wshobson): Find the cost of each feature and each request.
2. **eval-harness-first** (wshobson): Measure quality before changing anything.
3. **prompt-caching-strategy** (affaan-m): Find repeated text worth caching.
4. **context-engineering** (addyosmani): Send less, and send easy requests to a cheaper model.
5. **eval-harness-first** (wshobson): Re-test each change and list the savings.

## Works better connected (optional)

- **GitHub**: Reads the code from the repo you name. Without it: Asks you to put the code in a folder, or paste the files.
- **Billing export**: Checks the numbers against what you actually paid. Without it: Asks you to paste the bill total and attach your app's logs.

## Done when

Every check must hold before the job counts as done:

- `total-matches`: spend.csv adds up to the bill total within 2 percent, or the gap is explained, or it says the person gave no total and the sum is unchecked. Check it by: sum the cost column and compare
- `sums-shown`: Every saving shows requests × tokens × price with the price's source link and date. Check it by: read savings.md and redo one sum
- `diffs-apply`: caching.diff and routing.diff apply cleanly, and neither has been applied to the code. Check it by: run git apply --check on each
- `before-after`: Every change has a quality score before and after, or says it was not measured, and any drop is stated. Check it by: read savings.md
- `kept-apart`: Estimated savings and measured savings are in separate tables. Check it by: read savings.md

## Try it

> Run the cut-my-ai-bill autopilot.
