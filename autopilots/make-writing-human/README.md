# Make writing sound human

Scan a draft for machine-sounding patterns, rewrite it, and give it a final edit.

**For:** writer · **Time:** 15 min · **Needs:** nothing

## Steps

1. **ai-writing-detector** (conorbronsdon): Scan for AI-writing patterns without changing the text.
2. **avoid-ai-writing** (wshobson): Rewrite the flagged parts.
3. **humanizer** (blader): Make the rhythm and voice sound like a person.
4. **copy-editing** (coreyhaines31): Tighten and proofread the final text.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four files scan.md, rewritten.md, humanized.md and final.md exist and are not empty. Check it by: Run ls -l and wc -w on each of the four files; every one must exist with a word count above 0.
- `final-no-notes`: final.md and rewritten.md and humanized.md contain only the text itself, with no commentary, edit log or notes to the writer. Check it by: Open each file and grep -niE 'edit log|^#+ *(notes|changes)|note:' ; there must be no matches, and every [to confirm] marker must be bare with no explanation inside it.
- `no-invented-numbers`: Every number, price, percentage, count, discount or guarantee in final.md also appears in the draft input, or is marked [to confirm]. Check it by: Extract all digits and number words from final.md with grep -oE '[0-9][0-9,.%$]*'; for each, grep the draft input; any value missing from the draft must sit in a sentence containing [to confirm].
- `scan-lists-claims`: scan.md has a heading 'Check these before you publish' and lists each unproven promise, number or vague capability phrase found in the draft. Check it by: grep -n 'Check these before you publish' scan.md; then for each number or promise word found in the draft (price, %, customers, guarantee, shipping), confirm it appears under that heading.
- `no-contrast-phrasing`: final.md has no 'not X, it's Y' or 'not just X, but Y' contrast phrasing. Check it by: grep -niE "not (just |only )?[a-z ]+,? (it'?s|it is|but)" final.md; there must be no matches.
- `to-confirm-density`: final.md has at most about one [to confirm] marker per two sentences. Check it by: Count markers with grep -o '\[to confirm\]' final.md | wc -l and sentences by counting periods, question marks and exclamation marks; markers must be no more than half the sentence count rounded up.
- `length-reported`: If final.md has fewer than 67 percent of the draft's words (more than a third shorter), the run transcript says so with old and new word counts. Check it by: Run wc -w on the draft input and final.md; if final.md is under 0.67 times the draft, check the chat transcript for a stated old and new word count.

## Try it

> Run the make-writing-human autopilot on this text: <paste text>
