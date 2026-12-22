# Validate an idea

Find out whether an idea is worth building: demand, competitors, pricing and risks.

**For:** founder · **Time:** 30 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Ask questions one at a time until the idea is clear.
2. **before-you-build** (wshobson): Check demand, pricing and risks before any building.
3. **competitive-landscape** (wshobson): Map the alternatives and the gaps.
4. **pricing** (coreyhaines31): Suggest a price and tiers with reasons.
5. **doc-coauthoring** (anthropics): Write a short go / no-go report with the evidence.

## Works better connected (optional)

- **Google Drive**: Uses your notes and customer messages. Without it: Asks you the questions it needs.
- **Google Analytics**: Uses real visits if you already have a page. Without it: Looks for public signs of demand.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All five output files (clarified-idea.md, demand-check.md, competitors.md, pricing.md, validation-report.md) exist in the output folder and none is empty. Check it by: Run ls -l on the output folder and confirm each of the five names is present with size greater than 0 bytes.
- `key-and-markers-defined`: Each of demand-check.md, competitors.md, pricing.md and validation-report.md starts with a 2-line key that defines [to confirm] and [hypothesis]. Check it by: Open each of the four files and check that the first lines before the first heading are a key explaining both markers; grep -c for '[to confirm]' and '[hypothesis]' in those lines.
- `no-invented-competitors`: Every competitor, app or price named in competitors.md is in the person's inputs or answers, or is marked [to confirm], or has a source web address and date on its line. Check it by: Compare each proper noun and figure in competitors.md with the idea, known_competitors, customer_notes and the person's answers. Any other must sit on a line containing [to confirm], or a line with both a web address and a date.
- `demand-claims-labelled`: demand-check.md contains the headings 'Who wants this', 'Why they would pay', 'Single remarks, not evidence', 'Risks', 'Questions to ask customers' and 'First 3 things to find out', and every claim not found in the idea or customer_notes carries [to confirm] or [hypothesis]. Check it by: Run grep -n -E 'Who wants this|Why they would pay|Single remarks, not evidence|Risks|Questions to ask customers|First 3 things to find out' demand-check.md and confirm all six appear as headings. Compare the file's claims line by line with the idea and customer_notes inputs and check each unsupported line has a [to confirm] or [hypothesis] tag. Also grep that the phrase '(from the idea)' does not appear.
- `pricing-figures-match`: Every currency figure in pricing.md and validation-report.md that comes from the person matches the input, or their later correction where they gave one; any price range is tagged [hypothesis]; and the same figure is identical in every output file that mentions it. Check it by: grep -E for currency symbols, 'pounds' and digits across all output files. Compare each figure from the person with the idea and customer_notes inputs, using the corrected figure where their answers change one. Confirm the range line contains [hypothesis] and compare the repeated figure across files.
- `verdict-is-valid`: validation-report.md states exactly one verdict, which is Go, No-go, or Not yet with a named test and a pass mark labelled as the assistant's suggestion. Check it by: grep -n -E 'Go|No-go|Not yet' validation-report.md, confirm exactly one verdict line, and for Not yet confirm a test and a pass mark marked as a suggestion are present.
- `report-length-and-sections`: validation-report.md is one page of at most 450 words and contains a verdict, evidence, exactly three risks, a next test, a single next action and a Files list with a full folder path for each of the five outputs. Check it by: Run wc -w validation-report.md (must be 450 or fewer); grep for the section headings; count the risks; check the Files list names all five outputs with absolute or full folder paths.
- `no-skill-mentions`: No output file names the tools or steps used to produce the files, or any swap between them; the person's own use of the word skill is fine. Check it by: grep -n -i -E 'interview-me|before-you-build|competitive-landscape|competitor-profiling|doc-coauthoring|pricing skill' across all five output files. Fail on any match that refers to how the files were made; ignore matches inside the person's own words or idea.

## Try it

> Run the validate-an-idea autopilot for: <my idea>
