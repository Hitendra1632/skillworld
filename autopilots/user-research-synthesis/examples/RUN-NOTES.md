# RUN-NOTES: user-research-synthesis

All 3 steps run on 5 invented interview notes (people and quotes are made up; marked as such). customer_interview_analyzer.py was really run on the notes.

## Issues found
- customer-research covers three modes (analyse, online mining, primary research) and persona building. `how` restricts to the analysis mode, bans invented quotes, and makes the confidence labels and "fewer than 5 people" warning compulsory.
- The analyzer script in product-manager-toolkit is keyword-based: it reported neutral sentiment and just echoed "wants ..." lines as pain points. Not useful on summarised notes, so `how` says not to run it on themes. It could help on long raw transcripts.
- product-manager-toolkit's opportunity thinking is brief; ranking is by guess. Scores are labelled and each opportunity has "what would prove this wrong".
- doc-coauthoring is a 3-stage interactive workflow (context, refinement, reader testing); `how` forces one pass and a 2-page limit, with the "draft for the researcher to review" line.
- Input shape matters: notes must say which person said what. The ask now says so.

## Simulated
Nothing binary.

## autopilot.json changes already made
`how` on all steps; themes and readout are checkpoints; input ask asks for per-person labels.
