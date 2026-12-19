# Resume test
New session reads STATE-2-backlog.md (in a real run: ./codebase-health/STATE.md).
Conductor says: > I found saved progress for "Codebase health programme" on ./messy-project. Done: map, backlog (order approved after one revision). You're at stage 3 of 5: Fix one batch. Continue?
Simulated reply: "Yes." Conductor proceeds from STATE-2 + backlog.md alone: first backlog item becomes batch 1.
Finding: STATE records stage but not "which backlog items are done"; resume mid-loop (stage 3 repeated) is ambiguous. See RUN-NOTES.
