# Write a scholarship or grant application

Find your real story, draft the essay or statement to the funder's rules, make it sound like you and trim it to the word limit.

**For:** student · **Time:** 45 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Find the true story behind your application and what the funder should remember.
2. **doc-coauthoring** (anthropics): Write a first full draft that answers the prompt and fits the funder's rules.
3. **humanizer** (blader): Remove the stiff, generic feel so it sounds like you.
4. **copy-editing** (coreyhaines31): Fix errors, trim to the word limit and check the essay against the funder's rules.

## Works better connected (optional)

- **Google Drive**: Uses your CV and earlier essays. Without it: Asks you about yourself.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All four output files exist in the output folder and are non-empty: my-story.md, application-draft.md, application-voice.md, application-final.md. Check it by: Run ls -l on the folder and confirm each of the four named files is present with size above 0 bytes.
- `word-limit-met`: The essay text in application-final.md is at or under the limit the funder gave, in the funder's unit (words or characters); if no limit was given, application-final.md says so. Check it by: Read the limit and unit from prompt_and_rules or the chat answers. On the essay above the checklist, remove [ADD: ...] markers, then count each [check: ...] as one word with wc -w, or keep only the figure inside it and run wc -m, and compare. With no limit given, grep application-final.md for the sentence saying so.
- `no-invented-facts`: Every sentence in the essay of application-final.md traces to the user's about_me, prompt_and_rules or chat answers; no invented names, dates, amounts, qualifiers or motives. Check it by: For each essay sentence, confirm its facts, names and numbers appear in about_me, prompt_and_rules or the chat answers given to the judge (the source list in application-draft.md helps find them), or the sentence carries an [ADD] or [check] marker.
- `figures-match-input`: Every number in the essay of application-final.md (above the checklist) equals a figure in about_me, prompt_and_rules or a chat answer, and each hedged figure the essay uses that the person did not confirm is inside [check: ...]. Check it by: Run grep -o '[0-9][0-9,.]*' on the essay part only and compare each number with those three sources; for each used figure the person hedged (about, like, maybe, roughly), confirm it is wrapped in [check: ...] or was confirmed in chat.
- `gap-markers-explained`: Each unfilled gap is a bracketed [ADD: ...] or [check: ...] marker, no bare placeholder remains (such as TBD, XXX or [to confirm]), and the checklist glosses each marker type present. Check it by: Run grep -nE 'TBD|XXX|\[to confirm\]|\[insert' application-final.md and expect no matches; grep -c '\[ADD' and '\[check' and confirm the checklist has a gloss line for each type that has a nonzero count.
- `left-out-items-absent`: Nothing the user said not to mention in about_me appears in any of the four output files. Check it by: Take each item listed after 'do NOT want mentioned' in about_me and run grep -il on its key words across the four output files; expect zero matches.
- `criteria-checklist-present`: application-final.md ends with a checklist that marks each criterion in prompt_and_rules as met or partly met (each with one quoted essay phrase) or not met (with 'no sentence yet'), gives the deadline as given or says none was given, and has the line 'Your words and your facts: check everything is true before you submit.' Check it by: Run grep -n 'met' and grep -n 'Your words and your facts' on application-final.md; compare the criterion lines with the criteria in prompt_and_rules; grep -F each quoted phrase in the essay; confirm each not met line says 'no sentence yet'.
- `draft-not-overwritten`: application-voice.md is a separate file from application-draft.md and keeps every [ADD] and [check] marker from the draft unless the user confirmed the figure. Check it by: ls both files; grep -o '\[ADD[^]]*\]\|\[check[^]]*\]' on each and confirm every marker in the draft appears in the voice file, unless the person confirmed it. The two may read the same if no edit was needed.

## Try it

> Run the scholarship-or-grant-application autopilot. The prompt and rules are: <paste them>
