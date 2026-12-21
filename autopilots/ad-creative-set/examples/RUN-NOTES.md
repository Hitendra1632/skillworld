# RUN-NOTES: ad-creative-set

Run with a made-up product and 5 made-up reviews (EXAMPLE). No ads were published; no images generated.

## What did not fit
- product-marketing is written to read a codebase and save to .agents/product-marketing.md. Added a `how`: write product-context.md in the output folder from the inputs, mark unknowns ASK.
- ad-creative stops and asks for an `inputs/` folder of winning ads and reviews. Added a `how` saying customer-language.md is the grounded input, and quotes are numbered so each angle can cite one.
- Hand-counting characters was wrong in my first draft (several lines were off by 5 to 20). The fixed version was counted by script. Added a `how` line: count exactly and recount after editing.
- The skill is wide (four modes, many reference files); the autopilot uses mode 1 only.
- image assumes API keys; `how` restricts it to written briefs. banner-design is a fallback but is interactive.
- customer-research with only 5 quotes can only give thin conclusions; step asks it to say so.

## Simulated
- Nothing needed the web. Reviews are invented and labelled EXAMPLE.

## Changes made to autopilot.json
Added the `how` notes above (including exact character counting) and a closing disclaimer in the final step's file; checkpoints on context, ads and final.
