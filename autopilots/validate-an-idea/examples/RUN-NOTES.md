# RUN-NOTES: validate-an-idea

All 5 steps completed; handoffs worked (idea -> clarified -> demand/competitors -> pricing -> report).

## Issues
1. **Step 1 interview-me**: skill is explicitly a one-question-at-a-time interview that ends with a confirmed restatement and stops ("Terminal Turn & Stop Rule"). Saving is only offered, not default, and it saves to docs/intent/. Works as a checkpoint but cannot run unattended; the autopilot note should say so. I simulated answers.
2. **Step 2 before-you-build**: output is a 5-item short format, built for pre-build risk, so it did not use customer_notes as a first-class input; I folded them in. Fits fine.
3. **Step 3 competitive-landscape**: needs web research to be useful; offline it yields only categories. Competitors step has no instruction about unavailable search.
4. **Step 4 pricing** asks for business context and current performance (not applicable to a pre-launch idea); I used its "initial pricing" section.
5. **Step 5 doc-coauthoring**: a 3-stage interactive workflow with sub-agent reader testing; far heavier than "short go/no-go report". Used only its draft stage. Pricing/competitor facts flowed through correctly.

## Recommended autopilot.json changes
- Step clarify: add "This step is interactive. Ask at most 5 questions, then show the restated intent and wait for yes. Save as clarified-idea.md in the output folder."
- Step competitors: add "If you cannot search the web, list categories only and say what must be verified; never invent named competitors or prices."
- Step pricing: add "This is pre-launch: use the skill's initial-pricing guidance, not its sections about existing performance."
- Step report: add "Do not run the full doc-coauthoring workflow; skip reader testing, write a one-page report with a go/no-go verdict and explicit criteria. Flag where evidence is only anecdotal."
