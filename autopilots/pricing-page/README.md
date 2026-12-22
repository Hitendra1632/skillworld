# Build a pricing page from scratch

Choose your plans and prices, add a guarantee, write the pricing page and plan a simple price test.

**For:** founder · **Time:** 40 min · **Needs:** nothing

## Steps

1. **pricing** (coreyhaines31): Choose what you charge for, 2 or 3 plans (or the number the person asks for), and a first price for each.
2. **offers** (coreyhaines31): Add a fair guarantee and answer the main worries buyers have about paying.
3. **copywriting** (coreyhaines31): Write the words for the pricing page: headline, plan cards, comparison, questions and buttons.
4. **ab-testing** (coreyhaines31): Plan a simple, honest test of your first price with real people; with few customers this is a short set of conversations.

## Works better connected (optional)

- **Stripe**: Uses what your customers really pay and how they leave. Without it: Asks about your current customers.
- **Google Analytics**: Sizes the price test from real traffic. Without it: Uses the traffic figure you give.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files (pricing-plan.md, guarantee.md, pricing-page-copy.md, price-test-plan.md) exist in the output folder and each is longer than 200 characters. Check it by: Run ls and wc -c on the four files; each must exist and exceed 200 bytes.
- `plans-count-and-basis`: pricing-plan.md lists 2 or 3 plans, or the number the person asked for, each with a first price labelled 'starting price, not final' (on its line or in the table heading) and its own basis line. Check it by: Open pricing-plan.md and count plan rows: 2 or 3, unless the goal or answers ask for another number; then it must be that number and the file says 'you asked for N plans'. grep -i 'starting price' and confirm every plan has a price and a basis statement.
- `no-unmarked-guesses`: Every claimed fact the person did not type (competitor price; refund, cancel or fee terms; billing period; who pays; product feature, free trial, yearly discount; customer count or quote) carries a [to confirm] or [NEED: ...] marker, buttons included. Check it by: grep -n -i 'refund|cancel|fee|days|month|year|trial|discount' the four files, also read plan features and buttons, and compare with inputs and checkpoint answers. A hit counts only where the line states it as fact; the marker must be on that line. Exempt: proposed prices labelled 'starting price, not final' (line or table heading), with their billing period inside pricing-plan.md, and those amounts repeated; proposed plan limits marked as proposals; the 10 to 15 conversation count; list numbers; headings.
- `no-invented-facts`: No file states a customer count, testimonial, named customer or competitor number that the person did not type, unless it is marked [NEED: ...] or [to confirm]. Check it by: grep the files for digits, quotes and names; compare each one used as a customer count, testimonial, customer name or competitor number with the inputs and checkpoint answers. Not hits: proposed prices labelled 'starting price, not final', proposed plan limits marked as proposals, the 10 to 15 conversation count and its script question, list numbering, headings.
- `refund-consistent`: Every restatement of refund, guarantee or price in pricing-page-copy.md (including Questions and comparison cells) matches guarantee.md and pricing-plan.md in number, start point and [to confirm] hedge. Check it by: grep -n -i 'refund|guarantee|days|\$' in pricing-page-copy.md and compare line by line with guarantee.md and pricing-plan.md.
- `no-fragments`: pricing-page-copy.md has no broken fragments such as 'within 14 days .' and no stray unfilled placeholders other than [to confirm] and [NEED: ...]. Check it by: grep -n -E 'days \.|\s\.$|<[^>]+>|TODO|XXX' pricing-page-copy.md; expect no matches.
- `test-plan-fits-traffic`: price-test-plan.md names one question, versions, what to count, how many people and when to stop; with unknown or blank traffic it names no visitor counts and plans 10 to 15 conversations (or the number the person asked for), and invents no second price. Check it by: Open price-test-plan.md and the traffic input; if traffic is blank or 'don't know', grep for visitor numbers (expect none) and for '10' and '15' conversations (or the number the person asked for); confirm no price appears that is not in pricing-plan.md.

## Try it

> Run the pricing-page autopilot. My product is: <describe what you sell and who buys it>
