# Read the results of an A/B test

Turn the numbers from a finished A/B test into a fair verdict, the caveats, and a one-page readout your team can act on.

**For:** marketer · **Time:** 20 min · **Needs:** code execution

## Steps

1. **pandas-pro** (Jeffallan): Work out each version's sales rate, the gap between them and how sure we can be.
2. **ab-testing** (coreyhaines31): Explain in plain words what the numbers do and do not show, and let the person pick the next move.
3. **doc-coauthoring** (anthropics): Write a one-page summary your boss can read, with a clear next step.

## Works better connected (optional)

- **PostHog**: Reads the real variant counts and conversions instead of typed numbers. Without it: Asks you to paste visitors and conversions for each version.
- **Google Analytics**: Checks daily traffic and event totals for the test period. Without it: Uses the daily visitors you tell it.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: test-numbers.md, interpretation.md and readout.md all exist and are not empty. Check it by: Run ls -l on the three files and confirm each size is above 0 bytes.
- `no-unmarked-gaps`: Every fact not given by the person is marked [to confirm]; no file contains a bare placeholder such as TODO, TBD, ___ or <X>. Check it by: Run grep -nE 'TODO|TBD|___|<[A-Za-z ]+>' on the three files and expect no hits; for each [to confirm], check that the person did not give that fact (a measure named without its figures may be marked).
- `numbers-match-inputs`: The visitor and conversion counts for A and B in test-numbers.md equal the counts in the person's results input, and each stated rate equals conversions divided by visitors to two decimals. Check it by: Read the results input, recompute each rate with python3 (conversions / visitors * 100) and compare with test-numbers.md.
- `difference-and-size-correct`: The gap in points equals B rate minus A rate, and the rerun size per version equals 16 x p(1-p) / gap squared with p the combined rate, rounded as stated. With a gap of 0, the files say no size can be worked out from it (or size on a smallest gap the person named). Check it by: Recompute both with python3 from the counts in the input and compare with interpretation.md and readout.md.
- `first-line-rule`: The first line of interpretation.md is at most 32 words, contains no brackets, p-value or interval, includes 'even if the change did nothing', and has no 'but', 'yet' or 'however'. Check it by: Take line 1 of interpretation.md: wc -w for the count, grep -iE '\[|\]|p-value|interval|\bbut\b|\byet\b|however' for none, grep -i 'even if the change did nothing' for one hit.
- `decision-line`: interpretation.md ends with a line 'Decision: <option>' naming one option the person picked, with no note about who chose it. Check it by: Run tail -n 1 on interpretation.md and expect it to match '^Decision: ' and not equal 'Decision: pending'.
- `readout-neutral-and-clean`: readout.md is one page (at most 450 words), has a 'Next step:' line, ends with 'Draft for review before sharing.', has no 'you' or 'your' outside the person's quoted hypothesis, and has no N, D or formula. Check it by: Run wc -w on readout.md, grep -n 'Next step:' for one hit and tail -n 1 for the closing line. With python3, remove only the hypothesis sentence from a copy of the text, then search the rest for the whole words you or your (any case) and expect none. Read it for N, D or a formula.
- `hypothesis-and-facts-faithful`: readout.md quotes the person's hypothesis as typed (quotes only if not shortened) and states no fact, number or cause absent from the inputs or the other two files. Check it by: Compare the hypothesis in readout.md with the input text; for each number and claim in readout.md, find it in the inputs or test-numbers.md or interpretation.md, else fail.

## Try it

> Run the ab-test-readout autopilot. We changed <what you changed>. Results: <visitors and number of people who bought for each version>.
