# RUN-NOTES: win-a-client

All 6 steps run with invented people. proposal.docx not built (no python-docx; node docx unavailable); outline provided instead. NDA and proposal carry "draft for a professional to review".

## Issues
- Step 2 pricing: skill is SaaS-oriented (tiers, value metrics, seats). Needed manual adaptation to fixed-price freelance work. The offers skill is the better fit for services, so consider ordering offers before pricing, or telling pricing it is for a service.
- Step 1 customer-research handles interviews/reviews; with just a client brief it only yields cautious conclusions. Fine, but state "based on brief only".
- Step 4 doc-coauthoring is an interactive 3-stage workflow (context, refinement, reader testing). The autopilot's single-pass run skips refinement and reader testing; I wrote a short single-pass proposal.
- Step 6 draft-nda needs 8 inputs (company names, addresses, reps, information types, jurisdiction) but the autopilot only collects client_info and my_services. Addresses/dates remained placeholders. It is a mutual NDA by default, which matches.
- Step 6 reads only client_info, but should also use my_services (the second party's details).

## Recommended autopilot.json changes
- Collect extra inputs: `my_name`, `my_address`, `client_address`, `jurisdiction`, `project_deadline`; step 6 reads: client_info, my_services, jurisdiction.
- Step 2 text: "Set a price and 2-3 options for a fixed-price service (adapt the pricing skill from SaaS tiers to packages)."
- Consider swapping to order: insights, offer, pricing (offer scope informs price), then proposal.
- Step 4 text: "Write the proposal in one pass from the files; offer the interactive co-authoring review as optional afterward."
- Keep the Important disclaimer; also add it into proposal and NDA outputs (done manually here).
