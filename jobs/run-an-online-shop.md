# skillworld job: From product to repeat orders

Workflow `run-an-online-shop`, version 1.0.0.

Run an online shop from the first listing to ads that pay, answered customers, fair returns and a one-page report every week. This is several jobs in a row (First 2 weeks, then daily and weekly).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Customer and client details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.

STAGES
1. List the product. Feed `shop` to shops. Ask for product_facts, price and shop_rules; never invent a size or material.
   - Use job `product-listing-pack`.
   STOP and ask: Continue, revise, or skip the next one (write the ads)?
2. Write the ads. Feed product-listing-pack/facts.md to product_facts and product_and_offer. Ask for audience, platforms and real customer_words. Open lines in listing-check.md stay out of ads.
   - Use job `ad-creative-set`.
   STOP and ask: Continue, revise, or skip the next one (check the ads)?
3. Check the ads. Repeats monthly. Needs a real export after the ads have run; with none, pause here or skip. Ask for conversion_meaning, goal and margin. Name which ad in ad-set-final.md each result belongs to only if the export shows it.
   - Use job `audit-my-ads`.
   STOP and ask: Continue, revise, or skip the next one (answer customers)?
4. Answer customers. Repeats daily. Feed `shop` to business, and facts.md plus the shop's own policy to facts. Ask for messages. List order and return messages in triage.md with number, date and full text for the next stage; in reply-drafts.md write 'passed to orders and returns'.
   - Use job `customer-support-desk`.
   STOP and ask: Continue, revise, or skip the next one (handle orders and returns)?
5. Handle orders and returns. Repeats daily. Feed the order and return messages set aside in customer-support-desk/triage.md, to messages. Reuse the policy given there; ask for orders and today. Refunds are made by the person, one yes each.
   - Use job `orders-and-returns-desk`.
   STOP and ask: Continue, revise, or skip the next one (fix what comes back)?
6. Fix what comes back. Ask for reviews. Count customer reasons (customer_words, topic) from orders-and-returns-desk/orders-matched.csv into facts, without names. can_offer: only what the policy allows.
   - Use job `reviews-to-fixes`.
   STOP and ask: Continue, revise, or skip the next one (read the week)?
7. Read the week. Repeats weekly. Ask for this week's sales, ad spend and refunds really made; a decision is not a refund. Compare sales with the order export. Add counts from returns-queue.csv and triage.md, each named with its file and dates.
   - Use job `weekly-business-report`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
