# Validate an idea

Find out whether an idea is worth building: demand, competitors, pricing and risks.

**For:** founder · **Time:** 30 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Ask questions one at a time until the idea is clear.
2. **before-you-build** (wshobson): Check demand, pricing and risks before any building.
3. **competitive-landscape** (wshobson): Map the alternatives and the gaps.
4. **pricing** (coreyhaines31): Suggest a price and tiers with reasons.
5. **doc-coauthoring** (anthropics): Write a short go / no-go report with the evidence.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All five output files (clarified-idea.md, demand-check.md, competitors.md, pricing.md, validation-report.md) exist in the output folder and none is empty. Check it by: Run ls -l on the output folder and confirm each of the five names is present with size greater than 0 bytes.
- `key-and-markers-defined`: Each of demand-check.md, competitors.md, pricing.md and validation-report.md starts with a 2-line key that defines [to confirm] and [hypothesis]. Check it by: Open each of the four files and check that the first lines before the first heading are a key explaining both markers; grep -c for '[to confirm]' and '[hypothesis]' in those lines.
- `no-invented-competitors`: Every competitor, app or price named in competitors.md appears in the known_competitors input or the customer_notes input, or is marked [to confirm]; no unmarked invented names or prices. Check it by: Compare each proper noun and figure in competitors.md against the user's known_competitors text with grep; any name absent from the inputs must sit on a line containing [to confirm].
- `demand-claims-labelled`: demand-check.md contains the headings Who wants this, Why they would pay, Single remarks not evidence, Risks, Questions to ask customers and First 3 things to find out, and every claim not found in the idea or customer_notes carries [to confirm] or [hypothesis]. Check it by: grep -n for the six headings; then compare the file's claims line by line with the idea and customer_notes inputs and check each unsupported line has a [to confirm] or [hypothesis] tag. Also grep that the phrase '(from the idea)' does not appear.
- `pricing-figures-match`: Every currency figure in pricing.md and validation-report.md that comes from the user's inputs matches the input exactly, any price range is tagged [hypothesis], and the same figure is identical in every output file that mentions it. Check it by: grep -E for currency symbols, 'pounds' and digits across all output files; compare each against the idea and customer_notes inputs, confirm the range line contains [hypothesis], and diff the repeated figure across files.
- `verdict-is-valid`: validation-report.md states exactly one verdict, which is Go, No-go, or Not yet with a named test and a pass mark labelled as the assistant's suggestion. Check it by: grep -n -E 'Go|No-go|Not yet' validation-report.md, confirm exactly one verdict line, and for Not yet confirm a test and a pass mark marked as a suggestion are present.
- `report-length-and-sections`: validation-report.md is one page of at most 450 words and contains a verdict, evidence, exactly three risks, a next test, a single next action and a Files list with a full folder path for each of the five outputs. Check it by: Run wc -w validation-report.md (must be 450 or fewer); grep for the section headings; count the risks; check the Files list names all five outputs with absolute or full folder paths.
- `no-skill-mentions`: None of the output files mentions skill names or swaps (for example interview-me, before-you-build, competitive-landscape, competitor-profiling, pricing skill, doc-coauthoring). Check it by: grep -n -i -E 'interview-me|before-you-build|competitive-landscape|competitor-profiling|doc-coauthoring|skill' across all five output files and confirm zero matches.

## Try it

> Run the validate-an-idea autopilot for: <my idea>
