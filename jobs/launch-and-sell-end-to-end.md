# skillworld job: Launch and sell, end to end

Workflow `launch-and-sell-end-to-end`, version 1.0.0.

Take a product from launch plan and pricing through legal drafts, outreach, winning a client and a case study. This is several jobs in a row (3 weeks, about 45 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Plan the launch. Feed `product_brief` to product_brief. Ask for price_idea and target_timeline; never invent.
   - Use job `launch-a-product`.
   STOP and ask: Continue, revise, or skip the next one (set the price)?
2. Set the price. Feed `product_brief` to product_brief and any priced rivals the person names to competitor_prices. Ask for customers, feedback and traffic; never invent.
   - Use job `pricing-page`.
   STOP and ask: Continue, revise, or skip the next one (legal page drafts)?
3. Legal page drafts. Feed `product_brief` to product_facts context. Ask what is collected and why, services_used, user_location, children and business_details; never invent. Drafts for a professional to review.
   - Use job `website-legal-pages`.
   STOP and ask: Continue, revise, or skip the next one (start conversations)?
4. Start conversations. Feed launch-a-product/positioning.md to what_i_sell and target_buyer, and pricing-page/pricing-plan.md to price_to_quote (only a price the person confirms; with no plan or no yes, ask). Ask for proof, sender_name and the rest; never invent. The person sends.
   - Use job `cold-outreach-kit`.
   STOP and ask: Continue, revise, or skip the next one (win a client)?
5. Win a client. Feed `product_brief` to my_services, and to pricing_info only the price the person confirms for this job. pricing-page/pricing-plan.md, if it exists, holds draft product prices: show them, never quote them unconfirmed, and ask. Ask for client_info, discovery notes, terms and my_name; never invent. Skippable if no client has a need yet.
   - Use job `win-a-client`.
   STOP and ask: Continue, revise, or skip the next one (tell a customer story)?
6. Tell a customer story. Feed `product_brief` to my_product and win-a-client/proposal.md (if it exists and is for this customer) to what_you_did only after the person confirms what was delivered; a proposal is not proof of work done. Ask for transcript, permission and customer_details; never invent. Skippable if there is no customer conversation yet.
   - Use job `case-study-from-transcript`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
