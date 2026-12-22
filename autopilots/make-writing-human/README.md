# Make writing sound human

Scan a draft for machine-sounding patterns, rewrite it, and give it a final edit.

**For:** writer · **Time:** 15 min · **Needs:** nothing

## Steps

1. **ai-writing-detector** (conorbronsdon): Scan for AI-writing patterns without changing the text.
2. **avoid-ai-writing** (wshobson): Rewrite the flagged parts.
3. **humanizer** (blader): Make the rhythm and voice sound like a person.
4. **copy-editing** (coreyhaines31): Tighten and proofread the final text.

## Works better connected (optional)

- **Google Drive**: Learns your voice from your own past writing. Without it: Uses the sample you paste.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: scan.md, rewritten.md, humanized.md, final.md and the saved copy of the input, draft.txt, all exist and are not empty. Check it by: Run ls -l and wc -w on each of the five files; every one must exist with a word count above 0.
- `final-no-notes`: final.md and rewritten.md and humanized.md contain only the text itself, with no commentary, edit log or notes to the writer. Check it by: grep -niE 'edit log|^#+ *(notes|changes)|note:' on the three files. A match fails only if it is commentary addressed to the writer; a line or heading carried over from draft.txt passes. Every [to confirm] marker must be bare, with no explanation inside it.
- `no-invented-numbers`: Every number, price, percentage, count, discount or guarantee in final.md also appears in draft.txt, or is marked [to confirm]. Check it by: Run grep -oE '[0-9]+([.,][0-9]+)*%?' final.md and grep -niwE 'one|two|three|four|five|six|seven|eight|nine|ten|dozens?|hundreds?|thousands?|millions?|half|double|twice|free|guarantee[ds]?' final.md. Each hit that states a quantity or offer must also be in draft.txt or sit in a sentence with [to confirm]; ordinary wording such as 'this one' passes.
- `scan-lists-claims`: scan.md has a heading 'Check these before you publish' and lists each unproven promise, number or vague capability phrase found in draft.txt. Check it by: grep -n 'Check these before you publish' scan.md; then for each number or promise word in draft.txt above any 'Added at pause:' line (price, %, customers, guarantee, shipping), confirm it appears under that heading.
- `no-contrast-phrasing`: final.md has no 'not X, it's Y' or 'not just X, but Y' contrast phrasing. Check it by: Run grep -niE "not (just|only) [^.!?]*(but|it('|’)?s)|(not|isn('|’)?t) [^.!?,;]*[,;.] *(it('|’)?s|it is) " final.md. Read each match and fail only if it is a rhetorical 'not X, it's Y' contrast; a plain factual negation passes.
- `to-confirm-density`: No sentence in final.md has more than one [to confirm] marker. Check it by: Run grep -nE '\[to confirm\][^.!?]*\[to confirm\]' final.md, then read each sentence that has a marker (a marker just after a full stop belongs to the sentence before it); none may hold two.

## Try it

> Run the make-writing-human autopilot on this text: <paste text>
