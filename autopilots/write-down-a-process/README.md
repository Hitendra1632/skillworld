# Write down how a job is done so someone else can do it

Talk through a job you do from memory and get a step-by-step guide, a one-page checklist, a what-if sheet and a test to prove it works.

**For:** founder · **Time:** 40 min · **Needs:** nothing: describe the job in your own words, or paste a transcript or old notes

## Steps

1. **doc-coauthoring** (anthropics): Get the job straight before writing it up.
2. **doc-coauthoring** (anthropics): Ask only about the gaps that would stop someone.
3. **doc-coauthoring** (anthropics): Write the guide a newcomer can follow.
4. **doc-coauthoring** (anthropics): Make a one-page version for every day.
5. **doc-coauthoring** (anthropics): Say what to do when something goes wrong.
6. **planning-and-task-breakdown** (addyosmani): Plan a real try-out with someone new.
7. **doc-coauthoring** (anthropics): Tell you how to finish it and keep it true.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `steps-checkable`: Every numbered step in guide.md has a 'You know it worked when' line. Check it by: Count the numbered steps and the lines, and compare.
- `no-invented-steps`: Every step, warning and 'You know it worked when' sign in guide.md comes from process-facts.md or answers.md, or carries [ADD] or a [check marker. Check it by: Read each step, warning and sign and find its source.
- `checklist-matches`: Every numbered step in guide.md is covered by a step number or range in checklist.md, and no box points to a missing step. Check it by: Compare the step numbers in both files.
- `warnings-kept`: Every problem and 'must never happen' the person gave appears in guide.md or when-it-goes-wrong.md. Check it by: List them from the trouble input and process-facts.md and find each one.
- `no-secrets`: No output file holds a password, PIN, alarm code or key code. Check it by: Search all files for password, PIN, code and key, read every number of four or more digits, and search for any secret the person pasted.
- `next-clear`: next-steps.md has headings How this works, Today, This week and Keep it true, and lists every [ADD] left in guide.md. Check it by: Run grep '^#' next-steps.md; compare grep '\[ADD' guide.md with the list.

## Try it

> Run the write-down-a-process autopilot. I want to write down how I do <job> so someone else can do it.
