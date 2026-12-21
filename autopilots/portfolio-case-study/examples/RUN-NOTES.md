# RUN-NOTES: portfolio-case-study

All 3 steps run with an invented person; all numbers EXAMPLE.

## Issues found
- portfolio-case-study-writer ships sample figures (68% abandonment, USD 2M) and a tech-heavy structure; a first pass risked copying their style. Fixed with a `how`: use only the person's facts, use [ADD: ...] markers for gaps, never invent a number.
- It is written for designers, PMs and engineers; an operations story still fit the Problem/Process/Results shape, with Process kept short.
- humanizer is built for editing files in place and can rewrite more than wanted. Fixed: `how` says keep numbers and markers, write to a new file, return a short change list. It handled the [ADD]/[IMAGE] markers correctly.
- interactive-portfolio is mostly about building portfolio sites (hero, animations, code). Without a `how` it drifts into code; fixed to a one-page plan only. It assumes developer/designer portfolios; the plan was adapted to an operations role.
- Image-heavy advice (before/after, diagrams) cannot be produced here; they remain [IMAGE] spots for the person.
- No `needs` beyond writing; the autopilot works without code execution but the schema requires one need.

## Autopilot changes made
`how` on all three steps, a checkpoint after the draft (so facts are checked before polishing), optional writing_sample, three fallbacks for the voice step.
