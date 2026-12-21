# Build a pricing page from scratch

Choose your plans and prices, add a guarantee, write the pricing page and plan a simple price test.

**For:** founder · **Time:** 40 min · **Needs:** nothing

## Steps

1. **pricing** (coreyhaines31): Choose what you charge for, 2 or 3 plans, and a first price for each.
2. **offers** (coreyhaines31): Add a fair guarantee and answer the main worries buyers have about paying.
3. **copywriting** (coreyhaines31): Write the words for the pricing page: headline, plan cards, comparison, questions and buttons.
4. **ab-testing** (coreyhaines31): Plan a simple, honest test of your first price with real people; with few customers this is a short set of conversations.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files (pricing-plan.md, guarantee.md, pricing-page-copy.md, price-test-plan.md) exist in the output folder and each is longer than 200 characters. Check it by: Run ls and wc -c on the four files; each must exist and exceed 200 bytes.
- `plans-count-and-basis`: pricing-plan.md lists 2 or 3 plans, each with a first price labelled 'starting price, not final' and its own basis line. Check it by: Open pricing-plan.md; count plan rows (must be 2 or 3); grep -i 'starting price' and confirm every plan has a price and a basis statement.
- `no-unmarked-guesses`: Every competitor price, refund period, billing period and 'who pays' statement not typed by the user is followed by a [to confirm] marker. Check it by: grep -n for numbers/currency and 'refund|days|per month|yearly' in the four files and compare each against the user's inputs; any value not in the inputs must have [to confirm] on the same line.
- `no-invented-facts`: The files contain no customer counts, testimonials or competitor numbers that are absent from the user's inputs. Check it by: grep the files for digits, quotes and names; cross-check each against the inputs text; every one must appear in the inputs or be marked [NEED: ...] or [to confirm].
- `refund-consistent`: Every restatement of refund, guarantee or price in pricing-page-copy.md (including Questions and comparison cells) matches guarantee.md and pricing-plan.md in number, start point and [to confirm] hedge. Check it by: grep -n -i 'refund|guarantee|days|\$' in pricing-page-copy.md and compare line by line with guarantee.md and pricing-plan.md.
- `no-fragments`: pricing-page-copy.md has no broken fragments such as 'within 14 days .' and no stray unfilled placeholders other than [to confirm] and [NEED: ...]. Check it by: grep -n -E 'days \.|\s\.$|<[^>]+>|TODO|XXX' pricing-page-copy.md; expect no matches.
- `test-plan-fits-traffic`: price-test-plan.md names one question, versions, what to count, how many people and when to stop; with unknown or blank traffic it names no visitor counts and plans 10 to 15 conversations, and invents no second price. Check it by: Open price-test-plan.md and the traffic input; if traffic is blank or 'don't know', grep for visitor numbers (expect none) and for '10' and '15' conversations; confirm no price appears that is not in pricing-plan.md.

## Try it

> Run the pricing-page autopilot. My product is: <describe what you sell and who buys it>
