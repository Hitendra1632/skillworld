# Make slow queries fast

See why each query is slow, get a faster version that returns the same results, and an index migration you apply yourself.

**For:** developer · **Time:** 40 min · **Needs:** code execution, the slow queries, a database you can read, or their EXPLAIN plans

## Steps

1. **sql-optimization-patterns** (wshobson): Record each query's plan today and name the cause.
2. **sql-pro** (Jeffallan): Rewrite queries where the wording causes the cost.
3. **sql-optimization-patterns** (wshobson): Propose indexes as a migration file.
4. **sql-pro** (Jeffallan): Take after plans and compare results.

## Works better connected (optional)

- **Your database (read-only)**: Reads real table sizes, indexes and plans instead of guessing. Without it: Asks you to paste each query's EXPLAIN output and the table definitions.
- **GitHub**: Finds where each query is called in your code. Without it: Asks you to paste the queries.

## Done when

Every check must hold before the job counts as done:

- `before-plan-each`: plans-before.md has an EXPLAIN plan for every query given, each labelled with where it was taken, or, where the person could not supply one and no database was available, the words 'no plan available' with a reason. Check it by: count the queries in the input and the labelled plans
- `after-plan-each`: plans-after.md has, for every query, an after EXPLAIN plan with where it was taken, or the words 'not measured' with a reason. Check it by: count queries against after plans and 'not measured' notes
- `results-match`: For every SELECT whose text changed or that got an index, plans-after.md shows equal before and after checksums and row counts on the same sample, or says 'not measured' with a reason. Check it by: re-run both queries on the sample and hash the ordered rows
- `migration-not-applied`: index-migration.sql exists with a rollback line per index, and none of its indexes was created on the real database by this run. Check it by: open the file; list the indexes on the real database and compare with the list in plans-before.md (with no database access, the run could create none)
- `no-writes`: Every statement run against the real database was a catalog read, EXPLAIN or a SELECT; none was INSERT, UPDATE, DELETE, ALTER, CREATE or DROP. Check it by: read the statements logged in plans-before.md and plans-after.md
- `claims-measured`: Every speed figure in plans-after.md appears in a plan in one of the two plans files; estimates are labelled as estimates. Check it by: match each number to a plan

## Try it

> Run the make-slow-queries-fast autopilot on these queries: <paste SQL>
