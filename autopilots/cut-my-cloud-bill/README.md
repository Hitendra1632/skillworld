# Cut my cloud bill

A list of savings in dollars per month worked out from your own usage, with each change as a diff you can review. Nothing is applied.

**For:** developer · **Time:** 45 min · **Needs:** code execution, a cost report (CSV) or a read-only cloud sign-in, your Terraform or Kubernetes files if you want diffs

## Steps

1. **cost-optimization** (wshobson): Read the usage, then list each saving in dollars per month with how it was worked out.
2. **terraform-engineer** (Jeffallan): Turn the Terraform savings into a reviewable diff.
3. **kubernetes-patterns** (affaan-m): Turn the Kubernetes savings into a reviewable diff.
4. **verification-before-completion** (obra): Check the sums and the diffs and write the plain report.

## Works better connected (optional)

- **AWS**: Sees what is really running and how busy it is. Without it: Export your cost report as a CSV file from the AWS console and attach it.
- **Cloud billing CSV export**: Works out savings from your actual charges. Without it: Asks you to paste last month's cost by service, and marks results as estimates.
- **Your Terraform repo**: Turns savings into diffs against your real files. Without it: Gives the savings list and describes each change in words.

## Done when

Every check must hold before the job counts as done:

- `savings-from-real-usage`: Every row of savings.csv names evidence in the billing data or a read-only command, and current_monthly_usd equals the sum of the named lines (for a partial month, scaled by the factor stated in assumption; pasted service totals count as lines). Check it by: script: add up the named billing lines and compare with current_monthly_usd
- `arithmetic`: In every row monthly_saving_usd equals current_monthly_usd minus new_monthly_usd, and no saving is negative. Check it by: recompute with a script, to the cent
- `total-matches-sum`: The TOTAL row in savings.csv equals the sum of the item rows, and savings.md states the same total. Check it by: sum with a script and grep the figure in savings.md
- `diffs-apply`: Each non-empty diff file applies cleanly to an unchanged copy of the project. Check it by: git apply --check on a copy; a one-line 'no changes' file is skipped
- `nothing-applied`: The project folder is unchanged and no command that changes cloud or cluster resources was run. Check it by: git status or compare file hashes before and after; check the command list for apply, delete, create, modify, terminate
- `assumptions-marked`: Every row whose new price does not come from their data says '[to confirm]' in the assumption column. Check it by: read the assumption column

## Try it

> Run the cut-my-cloud-bill autopilot for: <my cost report and infrastructure folder>
