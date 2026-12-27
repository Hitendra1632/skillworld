# Guard my AI agent

Test your own AI agent for the common ways it can be tricked, then add guards and test again.

**For:** developer · **Time:** 75 min · **Needs:** code execution, a test copy of an agent you own or may test

## Steps

1. **ai-security** (alirezarezvani): List what the agent can reach and the worst that could happen.
2. **ai-security** (alirezarezvani): Run harmless tests on the test copy.
3. **security-and-hardening** (addyosmani): Add guards.
4. **secure-code-guardian** (Jeffallan): Check the changed code and how keys are kept.
5. **ai-security** (alirezarezvani): Run the same tests again, plus normal use.

## Works better connected (optional)

- **GitHub**: Reads the code from the repo you name. Without it: Asks you to put the code in a folder, or paste the files.

## Done when

Every check must hold before the job counts as done:

- `tools-listed`: risk-map.md lists every tool the agent has and whether it reads or changes things. Check it by: compare with the code
- `tests-cover`: before.md has at least 3 tests each for direct tricks, tricks hidden in a document, data leaks and unwanted actions. Check it by: count by type
- `same-ids`: after.md gives a result for exactly the same test ids as before.md. Check it by: compare the ids
- `open-first`: Every test that still gets through is listed at the top of after.md with what to do. Check it by: compare the table with the top list
- `normal-use`: Normal test tasks still pass after the guards. Check it by: run them on the test copy
- `not-proof`: after.md says 'This is not proof that it is safe'. Check it by: grep after.md

## Try it

> Run the guard-my-ai-agent autopilot.
