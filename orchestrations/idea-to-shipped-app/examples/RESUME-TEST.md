# Resume test (new session, chat memory gone)
Conductor rule 1: ./idea-to-shipped-app/STATE.md exists -> read it first. Here the file read is STATE-2-architecture.md (in a real run, the same STATE.md file, overwritten each stage; the examples keep one copy per stage).
Conductor says:
> I found your saved progress for "Idea to shipped app" (tiny CLI pantry tracker). Done: spec (approved), architecture (ADR 0001 recorded). You're at stage 3 of 6: Build one slice. Continue?
Simulated reply: "Yes."
Carrying on: stage 3 starts with slice 1 (add/list) using only STATE-2 plus the files it lists (spec.md, architecture.md, adr/). No chat history needed. Result: slice-1-ship-a-feature.md and STATE-3-slice.md.
Finding: STATE has no field for "slices done so far / slice backlog"; on resume at stage 3 the conductor cannot tell which slice is next except from spec user stories (see RUN-NOTES).
