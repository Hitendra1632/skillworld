# RUN-NOTES: pricing-page

All 4 steps run on invented inputs. Checkpoints (plan, copy) were treated as approved.

## Issues found
- pricing: skill asks many context questions and likes "$10/$100/$1,000" and tiers; fine for software, but it would search for competitor prices. Added `how`: no web, mark [to confirm].
- offers: built for services and courses. For a subscription product it needed trimming (no bonus stacks, no fake scarcity). `how` added.
- copywriting: asks for page purpose and proof. No real testimonials exist, so [NEED: ...] markers were used. `how` says never invent proof.
- ab-testing: with ~1,200 visitors a month a proper split test is not realistic. The plan says so and offers a low-traffic route. `how` added.
- Competitor prices are the founder's memory only; nothing was looked up (no web).

## Simulated
Nothing binary. No web access used.

## autopilot.json changes already made
`how` on all 4 steps; plan and copy are checkpoints; optional traffic input added so the test step can be honest.
