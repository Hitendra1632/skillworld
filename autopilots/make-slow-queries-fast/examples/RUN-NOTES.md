# RUN-NOTES: make-slow-queries-fast

The shop, its data and the queries are made up. The run was done on a throwaway local Postgres 14 with two databases: shop_live (stands in for the real one) and shop_copy. 20,000 customers and 300,000 orders were generated. The person's answers and yes are simulated. To rerun `python3 verify.py` you need those two databases; drop the two indexes on shop_copy first.

## done_when checks tested with tools
- before-plan-each: PASS (3 queries, 3 plans in plans-before.md).
- after-plan-each: PASS (3 after plans, each labelled "safe copy").
- results-match: PASS (verify.py: ordered full results hash the same on old/live, new/live, new/copy; 17, 1 and 200 rows).
- migration-not-applied: PASS (verify.py asserts the live index list is unchanged; each index has a rollback line).
- no-writes: PASS (the live statements listed in both plan files are catalog reads, EXPLAIN and SELECT, run inside READ ONLY transactions).
- claims-measured: PASS (no speed figure is claimed beyond the planner costs shown in the plans).

## Not tested
Real timings (EXPLAIN ANALYZE was not run), production data volumes, the CONCURRENTLY statements against a busy database, MySQL, and the GitHub connection.

## Found while testing
Running several statements in one `psql -c` prints only the last result, so the first version compared empty outputs. verify.py now passes one `-c` each and refuses an empty result. The new index on (customer_id, created_at) is not used by Q3, so the migration says so.
