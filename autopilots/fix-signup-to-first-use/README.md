# Fix the gap between sign-up and first use

See where new users drop off, get a better first-use flow, a short win-back message sequence and a simple test plan.

**For:** founder · **Time:** 40 min · **Needs:** nothing

## Steps

1. **analytics** (coreyhaines31): Map where new people drop off between sign-up and their first real use, and which gap is biggest.
2. **onboarding** (coreyhaines31): Design a better first-use flow that gets a new person to the first moment the product works for them, quickly.
3. **churn-prevention** (coreyhaines31): Write a short win-back message sequence for people who signed up and went quiet.
4. **ab-testing** (coreyhaines31): Plan a simple, honest test of the new first-use flow and the win-back messages.

## Works better connected (optional)

- **PostHog**: Shows where people really drop off. Without it: Uses the drop-off numbers you give it.
- **Microsoft Clarity**: Shows where people click and get stuck. Without it: Uses what your users said.
- **Google Analytics**: Gives sign-up page traffic and steps. Without it: Uses the drop-off numbers you give it.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: dropoff-map.md, first-use-flow.md, win-back-messages.md, test-plan.md. Check it by: ls -l the output folder and confirm each of the four named files has size > 0.
- `counts-match-inputs`: Every sign-up, first-use and back-a-week-later count shown in dropoff-map.md equals the number the user gave in drop_off_numbers, with none invented; if none were given, the file plans a 3-count method instead. Check it by: Open dropoff-map.md and compare each sign-up, first-use and back-a-week-later count with drop_off_numbers. Shares or differences correctly calculated from those numbers, and the '7+ days' definition, are allowed; any other count fails.
- `guesses-tagged`: Every cause of drop-off that the user did not state, and the 'back a week later' definition, carries a [to confirm] tag in dropoff-map.md. Check it by: grep -c '[to confirm]' dropoff-map.md; read each listed cause and check that it traces to the user's what_users_said or is tagged.
- `flow-length`: first-use-flow.md lays out 3 to 5 numbered steps and names exactly one first-win action using the user's own words for the action. Check it by: Open first-use-flow.md, count the numbered steps (3 to 5 passes), and grep for the user's action word from product_and_signup in the first-win line.
- `no-unmarked-claims`: Every product claim or feature the user did not mention (for example a welcome email, a time limit, a daily habit, a target) in first-use-flow.md and win-back-messages.md is tagged [ADD: confirm] or [ADD: confirm built]. Check it by: Read both files against product_and_signup; for each feature, time word or target not in the inputs, confirm an [ADD: confirm] tag sits on that sentence.
- `winback-three-messages`: win-back-messages.md contains exactly 3 messages, each ending with an unsubscribe stop line, with no discount or cancel-flow text and no offer to do work for the reader. Check it by: Count the message headings (expect 3), grep -i for 'unsubscribe' in each, and grep -iE 'discount|% off|cancel|we will book|we can set up|sample' to confirm none appear.
- `consent-flagged`: win-back-messages.md flags the email-permission question before the first message whenever contact_and_consent is missing, 'no' or 'not sure'. Check it by: Compare contact_and_consent with the top of win-back-messages.md; if the answer was not a clear yes to both questions, confirm a permission warning appears before message 1.
- `test-plan-baseline`: test-plan.md uses last month's share as the baseline, or, when the user did not give both the sign-up and first-use counts, or first-use exceeds sign-ups and was not corrected, marks the baseline [to confirm] with no share; never 'today'. It gives no invented sample-size number, ends with a 'Do this week:' action naming where to look, and lists at most 3 open items. Check it by: Read the baseline line: with both counts in drop_off_numbers and no unresolved conflict it shows last month's share, otherwise [to confirm] and no share; it is never 'today'. Confirm any quoted last-month counts or shares match, or are calculated from, drop_off_numbers; the planned 20 sign-ups to check and 5 walkthroughs are not last-month counts or sample sizes. grep -n 'Do this week' test-plan.md and read that line for a named place. Count the open items (3 or fewer).

## Try it

> Run the fix-signup-to-first-use autopilot. My product is: <what it does>, and after sign-up people <what happens next>.
