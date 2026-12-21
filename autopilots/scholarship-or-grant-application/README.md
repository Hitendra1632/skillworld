# Write a scholarship or grant application

Find your real story, draft the essay or statement to the funder's rules, make it sound like you and trim it to the word limit.

**For:** student · **Time:** 45 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Find the true story behind your application and what the funder should remember.
2. **doc-coauthoring** (anthropics): Write a first full draft that answers the prompt and fits the funder's rules.
3. **humanizer** (blader): Remove the stiff, generic feel so it sounds like you.
4. **copy-editing** (coreyhaines31): Fix errors, trim to the word limit and check the essay against the funder's rules.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All four output files exist in the output folder and are non-empty: my-story.md, application-draft.md, application-voice.md, application-final.md. Check it by: Run ls -l on the folder and confirm each of the four named files is present with size above 0 bytes.
- `word-limit-met`: The essay text in application-final.md is at or under the word limit given in prompt_and_rules, counting markers removed and each bracketed figure as one word. Check it by: Read the word limit from prompt_and_rules. Strip [ADD: ...] markers, count each [check: ...] as one word, run wc -w on the essay part above the checklist, and confirm the count is not above the limit.
- `no-invented-facts`: Every sentence in the essay of application-final.md traces to the user's about_me, prompt_and_rules or chat answers; no invented names, dates, amounts, qualifiers or motives. Check it by: Open the 'Where each sentence came from' list in application-draft.md and about_me; for each essay sentence, grep for its key nouns, numbers and names in about_me and confirm each appears there, or the sentence carries an [ADD] or [check] marker.
- `figures-match-input`: Every number in application-final.md equals a figure in about_me or prompt_and_rules, and every hedged input figure (about, like, maybe, roughly) appears as [check: ...] rather than as an exact number. Check it by: Run grep -o '[0-9][0-9,.]*' on application-final.md and compare each against the numbers in the inputs; grep the inputs for hedge words near each figure and confirm the final file wraps it in [check: ...].
- `gap-markers-explained`: Each unfilled gap is a bracketed [ADD: ...] or [check: ...] marker, no bare placeholder remains (such as TBD, XXX or [to confirm]), and the checklist glosses each marker type present. Check it by: Run grep -nE 'TBD|XXX|\[to confirm\]|\[insert' application-final.md and expect no matches; grep -c '\[ADD' and '\[check' and confirm the checklist has a gloss line for each type that has a nonzero count.
- `left-out-items-absent`: Nothing the user said not to mention in about_me appears in any of the four output files. Check it by: Take each item listed after 'do NOT want mentioned' in about_me and run grep -il on its key words across the four output files; expect zero matches.
- `criteria-checklist-present`: application-final.md ends with a checklist that lists each criterion from prompt_and_rules marked met, partly met or not met, each with one quoted phrase from the essay, plus the deadline as given and the closing line 'Your words and your facts: check everything is true before you submit.' Check it by: Run grep -n 'met' and grep -n 'Your words and your facts' on application-final.md; count the criterion lines and compare with the criteria named in prompt_and_rules; confirm each quoted phrase appears verbatim in the essay with grep -F.
- `draft-not-overwritten`: application-voice.md is a separate file from application-draft.md and keeps every [ADD] and [check] marker from the draft unless the user confirmed the figure. Check it by: Run diff on the two files to confirm they differ; grep -o '\[ADD[^]]*\]\|\[check[^]]*\]' on each and confirm every marker in the draft appears in the voice file.

## Try it

> Run the scholarship-or-grant-application autopilot. The prompt and rules are: <paste them>
