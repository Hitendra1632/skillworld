# Simulated gate answers (fictional Maya)

| Stage | Gate question | Answer | Branch |
|---|---|---|---|
| question (1st pass) | Is the scope right? | "no - too broad, I can't cover all shops and all cities" | question (loop) |
| question (2nd pass) | Is the scope right? | "yes" | sources |
| sources | (no gate in orchestration.json) | conductor still stops at end of stage (rule 4); "ok, continue" | outline |
| outline (1st) | Approve the outline? | "revise - merge the two background chapters" | outline (loop) |
| outline (2nd) | Approve the outline? | "approve" | chapter |
| chapter (1st, Introduction) | Another chapter, or ready to polish? | "another" | chapter (loop) |
| chapter (2nd, Method) | Another chapter, or ready to polish? | "done (rest written offline later)" | polish |
| polish | autopilot checkpoint after humanizer | "looks fine, go on" | defence |
| defence | end of workflow | "great, I'll review the slides myself" | END |

Non-default branches proven: scope `no`, outline `revise`, chapter `another`. Each looping stage was run at most twice.
