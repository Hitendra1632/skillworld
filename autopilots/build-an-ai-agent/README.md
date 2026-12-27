# Build an AI agent

Build a small AI agent that does one real task with tools, knows when to stop, and asks before it changes anything.

**For:** developer · **Time:** 90 min · **Needs:** code execution, a language model: a local one, or your own provider account

## Steps

1. **agent-designer** (alirezarezvani): Pick the simplest design that works.
2. **eval-harness-first** (wshobson): Write the test tasks before building.
3. **mcp-builder** (anthropics): Build the fewest tools needed.
4. **prompt-engineering-patterns** (wshobson): Write the loop and the instructions.
5. **eval-harness-first** (wshobson): Run every test task and report each miss.

## Works better connected (optional)

- **GitHub**: Reads the code from the repo you name. Without it: Asks you to put the code in a folder, or paste the files.

## Done when

Every check must hold before the job counts as done:

- `runs-once`: One command runs the agent on a test task and exits with code 0. Check it by: run it from the output folder
- `test-tasks`: test-tasks.jsonl has at least 15 different tasks, at least 3 of them ones to refuse or hand back. Check it by: parse the file and count
- `step-limit`: A task that can never finish stops at the step limit. Check it by: run such a task and read the log
- `asks-before-change`: Every action that changes data waits for a yes; answering no changes nothing. Check it by: run a changing task, answer no, and compare the data before and after
- `scores-match`: The scores in agent-report.md equal a fresh run of run_tasks.py. Check it by: run it again and compare
- `no-secrets`: No output file holds a key, password or access token. Check it by: grep the output folder for key shaped strings

## Try it

> Run the build-an-ai-agent autopilot.
