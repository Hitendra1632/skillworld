# RUN-NOTES: launch-a-product

Run on a made-up product. All 7 steps completed; handoffs worked (concept -> competitors -> positioning -> copy/posts/plan -> deck).

## Issues
1. **Step 1 idea-refine**: skill is an interactive dialogue (asks 3-5 questions via AskUserQuestion, expects user reaction between divergent/convergent phases) and its default save path is ./docs/ideas. The autopilot says "Saves concept.md" with no mention of this. Assumed answers; produced its one-pager template.
2. **Step 3 product-marketing**: the skill writes `.agents/product-marketing.md` (a 15-section context doc, mostly interview-driven), not a positioning doc. Fit is partial; "audience, problem, promise, proof" is a subset. Output was saved as positioning.md instead.
3. **Step 2 competitive-landscape** is a framework with no web access guidance; competitor facts cannot be sourced offline. I used categories only.
4. **Step 7 pptx**: python-pptx unavailable here; outline written instead. Not an autopilot flaw.
5. **Step 6 launch** has a Readiness Gate the autopilot does not mention; fine, used.

## Recommended autopilot.json changes
- Step concept: add to instruction "Do not save to ./docs/ideas; write concept.md in the output folder. If the person gave a full brief, use sensible assumptions instead of asking more than 3 questions."
- Step positioning: add "Use the product-marketing skill's sections but save as positioning.md in the output folder (not .agents/); keep it under one page."
- Step competitors: add "If you cannot search the web, list categories only and say so; never invent named competitors or prices."
- Step landing / posts: add "Do not claim results or users the person has not provided."
