# Design critique and fix list

Get an honest review of one screen or page, and an ordered list of fixes with exact sizes, colours and wording that you or a developer can apply.

**For:** designer · **Time:** 30 min · **Needs:** nothing

## Steps

1. **impeccable** (pbakaus): Review the screen like a design director: what works, the biggest problems ranked by severity, and a score against ten usability rules.
2. **unslop** (heydamir): Check the screen against the list of tell-tale signs of generic, machine-made design and note where each one appears. This step may find nothing, which is a fine result.
3. **copywriting** (coreyhaines31): Fix the words on the screen: headlines, buttons and labels, changing only what is weak.
4. **visual-design-foundations** (wshobson): Turn all findings into one ordered fix list with exact type sizes, spacing steps and colour values.

## Works better connected (optional)

- **Figma**: Reads the real frame, spacing and colours. Without it: Asks for a screenshot of the screen.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All four output files exist and are non-empty: critique-report.md, slop-audit.md, ui-copy-fixes.md and fix-list.md. Check it by: ls -l the output folder and confirm each of the four names is present with size above 0 bytes (test -s).
- `no-render-claims`: critique-report.md states that nothing was rendered and reviews from the description only (or from the user's screenshot), and fix-list.md ends with the exact line 'Nothing was rendered; colour ratios computed by hand.' Check it by: grep -i -E 'description only|from your screenshot' critique-report.md; tail -n 3 fix-list.md and confirm the closing line is present word for word.
- `rules-checked-line`: critique-report.md contains a line of the form 'Rules checked: X of 10' with X between 0 and 10, and every finding has an id F1, F2... and a severity P0, P1, P2 or P3. Check it by: grep -E 'Rules checked: [0-9]+ of 10' critique-report.md; grep -cE '^.*\bF[0-9]+\b' critique-report.md and confirm each finding line also contains P0, P1, P2 or P3.
- `fix-count-matches`: The fix count stated in the opening verdict of fix-list.md equals the number of numbered fix lines in the list. Check it by: Read the verdict line in fix-list.md for the stated number; count lines in the list starting with a number and a full stop (grep -cE '^[0-9]+\.'); the two numbers must be equal.
- `fixes-have-fields`: Every numbered fix in fix-list.md names a finding id (F followed by a number, or 'audit' or 'copy' when no critique finding covers it), a current value, a new value and a reason, and any contrast figure is written as 'X:1' with 'needs 4.5:1'. Check it by: Open fix-list.md and check each numbered line for an F-id that exists in critique-report.md (or 'audit' or 'copy' for an item found in slop-audit.md or ui-copy-fixes.md), a current and new value, and a reason; grep -E '[0-9.]+:1' fix-list.md and confirm each ratio line includes 'needs 4.5:1'.
- `no-invented-facts`: Every fact the four outputs state about the user's screen (current sizes, colours, spacing, on-screen text and claims) matches the user's answers or screenshot, or is tagged [assumed] or [inferred], and no bare number beside a title is called a price. Exempt: computed contrast ratios and the 4.5:1 threshold, counts and scores, finding and severity ids, list numbering, the spacing scale, the autopilot's fixed sentences and headings, and new values or labels marked [assumed] or [your choice]. Check it by: Compare only two things with the user's answers (screen input and later replies): values reported as current (after 'current:', in a Before column, or described as what the screen has now) and quoted on-screen text. Ignore tagged ones and the exempt items. grep -in 'price' the outputs and confirm none labels a number the user did not call a price.
- `unconfirmed-marked`: Each open question or unstated item in the outputs carries a tag [to confirm], [assumed], [inferred] or 'not stated', and no answered question remains listed in Questions or Open points. Check it by: grep -n 'Questions\|Open points' critique-report.md fix-list.md; for each listed item confirm a tag is present and that the user's inputs do not already answer it.
- `spacing-on-scale`: Every new padding, margin and gap value in fix-list.md is on the 4px scale (0, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64) and every new font weight is 400 to 500, except on lines marked [your choice] for a value the person asked for or must keep. Check it by: In fix-list.md, skip lines marked [your choice] after confirming their value is in the user's messages. On the other lines, test only what follows 'new:': each padding, margin and gap px value must be on the scale and each weight 400 to 500. Do not test current values or widths. A spacing or weight line with no 'new:' fails.

## Try it

> Run the design-critique-fix-list autopilot. The screen is: <paste HTML or describe it>. Visitors are: <who>. They should: <one action>.
