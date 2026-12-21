# RUN-NOTES: research-paper

All 5 steps run with a made-up draft. Binary talk-slides.pptx not built (no python-pptx). Sources are simulated and flagged.

## Issues
- Step 1 paper-lookup and step 2 literature-review both need network/APIs; offline they produce only placeholders, so sources.md -> literature-review.md carries no real evidence. The autopilot should say "needs internet" and that the review is only as good as sources.md.
- Step 2 literature-review does its own searching, so the dependency on sources.md is weak; it also assumes biomedical databases (PubMed etc.). Education topics need ERIC/OpenAlex.
- Step 3 research-paper-writing is tuned for ML/CV/NLP papers; a social-science policy draft fits only partially.
- Step 4 scholar-evaluation is not a numeric reviewer and refuses scoring people; fine here, but "critique" output is qualitative only.
- Step 5 presenting-conference-talks expects a compiled LaTeX paper (and python-pptx); input is a markdown draft. It also targets ML/systems conferences.
- Draft had missing numbers; the skills did not stop to ask. Polish step must not invent figures (placeholders used).

## Recommended autopilot.json changes
- Add a "needs internet" note and a rule: if no live access, label every source SIMULATED and stop at the step 2 checkpoint.
- Step 2 text: "Review the literature using sources.md; use discipline-appropriate databases (not only biomedical)."
- Step 3 text: "Improve the draft using the review; never invent numbers; mark gaps [TO FILL]. Works best for ML-style papers."
- Step 5 text: "Make talk slides and speaker notes from the polished draft (markdown input is fine)."
- Mention in the collect step an optional `audience`/`talk_length` input.
