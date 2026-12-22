# RUN-NOTES: cut-my-cloud-bill

A made-up example, written by hand to the autopilot's steps; the skills themselves were not run end to end.

## Tested
- savings-from-real-usage: each current_monthly_usd equals its billing.csv line (script). Pass.
- arithmetic: recomputed to the cent, none negative. Pass.
- total-matches-sum: 168.24 equals the TOTAL row and appears in savings.md. Pass.
- diffs-apply: `git apply --check` of terraform-changes.diff on a fresh copy succeeded; the Kubernetes file is a one-line 'no changes'. Pass.
- nothing-applied: project/ was edited only as a copy to make the diff; no cloud or cluster command was run. Pass.
- assumptions-marked: every row with a saving has '[to confirm]'. Pass.

## Not tested here
`terraform validate` (not installed), a real AWS account, real prices.
