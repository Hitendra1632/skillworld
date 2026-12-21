# Choose between two job offers

Work out what matters to you, compare the offers fairly, get a hard second opinion and leave with a one-page decision.

**For:** jobseeker · **Time:** 30 min · **Needs:** code execution, docx tooling (python-docx or docx npm), or the raw-XML fallback

## Steps

1. **interview-me** (addyosmani): Find out what you really want from the next job, and how much each thing weighs.
2. **offer-comparison-analyzer** (davila7): Compare the offers side by side: total yearly pay, perks, growth, risk and a weighted score (a 1 to 5 mark on each thing you care about, times how much it matters, added up).
3. **idea-refine** (addyosmani): Test how solid the leading offer is: the best argument against it, what you may be taking for granted, and whether to wait.
4. **docx** (anthropics): Turn the result into a one-page decision memo you can keep or share with family or a mentor.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four outputs exist and are non-empty: priorities.md, offer-comparison.md, stress-test.md and decision-memo.docx (or decision-memo.pdf when no docx tooling was available). Check it by: Run ls -l in the output folder and confirm each file has size above 0; for the memo, unzip -t decision-memo.docx exits 0 (or the PDF opens).
- `no-unmarked-gaps`: Every unknown number or fact in priorities.md, offer-comparison.md and stress-test.md is tagged [to confirm]; the memo has no bracket tags and writes 'not yet known' for gaps. Check it by: grep -n for blank cells, 'TBD' and '?' in the three .md files and check each gap carries [to confirm]; extract memo text (unzip -p decision-memo.docx word/document.xml) and grep for '[' and ']' (expect none).
- `weights-sum-100`: The weights in priorities.md, including any 'unallocated' line, add up to exactly 100, and the stated count of [assumed] points equals the sum of points tagged [assumed]. Check it by: Open priorities.md, add the weights and the [assumed] weights with python3, and compare with the totals the file states.
- `figures-match-inputs`: Every pay, bonus, notice, start-date and commute figure in offer-comparison.md appears in the user's pasted offers; untyped benefits read 'not stated', never 'none'; company names are spelled as typed. Check it by: Compare each figure and company name in offer-comparison.md against the offers input with grep; grep -i for 'none' and 'not in writing|not in the contract|not guaranteed' and confirm each hit is backed by the user's own typed words.
- `score-arithmetic`: Each weighted score in offer-comparison.md equals the sum of mark times weight over all factors; a gap under 0.1 is labelled 'too close to call' with no recommendation, and the file ends with an 'Ask each company' section. Check it by: Recompute each offer's weighted score from the marks and weights with python3 and compare to the file; grep for 'too close to call' when gap is under 0.1 and for 'Ask each company'.
- `stress-test-parts`: stress-test.md contains the flip sentence ('The lead would flip only if ...') or states the lead is too close to call, names a favourite or 'none', gives a wait-or-decide line and a deadline line, and ends with 'Advice to think with, not a decision for you.' Check it by: grep stress-test.md for each of those phrases and confirm the last line matches exactly.
- `memo-format`: decision-memo is under 350 words, has exactly 3 questions each with one question mark and no 'and', and opens with the flip sentence copied exactly from stress-test.md. Check it by: Extract text (unzip -p decision-memo.docx word/document.xml, strip tags) and wc -w; count '?' characters in the questions section; diff the opening sentence against the flip sentence in stress-test.md.
- `memo-fonts-and-table`: The memo body is 10 pt or larger and the table is 9 pt or larger, and its table figures equal those in offer-comparison.md. Check it by: Inspect word/document.xml w:sz values (half-points: body at least 20, table at least 18) with grep; compare table cell values against offer-comparison.md.

## Try it

> Run the choose-between-job-offers autopilot. My offers are: <paste each offer>. Savings and who depends on me (optional): <...>. Deadline (optional): <...>
