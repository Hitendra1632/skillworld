# RUN-NOTES: zero-to-launch (simulated conductor run)
## Result
All 6 stages run. Gate branches proved: validate `pivot` (run twice, once), then `go`; launch-day `ready`. Resume test passed (RESUME-TEST.md). Nothing was published/posted/deployed/spent. The `adjust` branch was not exercised.
Honesty: I read the conductor, orchestration.json, the 4 autopilots and the full or skimmed (head + key lines) text of the 9 direct skills; I did NOT read every line of long skills (launch, social, pricing, startup-metrics-framework ~300-480 lines) or the autopilot-only skills (theme-factory etc. beyond folder checks). Outputs are condensed (60-line cap), not full-length deliverables.
## Broken handoffs / misfits
1. `position` saves positioning.md + pricing.md but product-marketing writes `.agents/product-marketing.md` and asks many questions conversationally; the conductor does not say to copy it. Later skills (pricing, copywriting, social, launch) look for that file, so it is the real shared context.
2. File-name collision: autopilot validate-an-idea outputs `pricing.md` into ./validate-an-idea-output/, stage `position` also saves `pricing.md` into ./zero-to-launch/. The conductor never says where autopilot outputs go (autopilots write to their own `<slug>-output/`, not ./zero-to-launch/).
3. `validate` stage `pricing` (autopilot) and `position` `pricing` duplicate work; position should reuse validation price range.
4. interview-me (autopilot step 1) is interactive, needs a live person; fine here but fails in scheduled runs.
5. brand autopilot's `poster.pdf`: no PDF/binary tool -> SIMULATED outline; autopilot fallback exists but the declared output list still says poster.pdf.
6. launch skill is SaaS/Product Hunt oriented and its checklist contains items that publish ("Blog post published"); handled by marking all as the person's to do. Conductor stage text already says so but the skill itself does not.
7. growth-loop: startup-metrics-framework assumes real numbers and Series-A metrics; useless in week 1. content-week autopilot is a 7-step autopilot with 2 checkpoints, heavier than a "weekly" loop (~40 min).
8. STATE.md template has no place for answers to autopilot inputs (banner_platforms, topic_and_audience), so a resumed session re-asks.
9. `adjust` gate returns to `page-and-content` but STATE has no field for what to adjust.
## Simulated
Web research (competitors left [to confirm]); poster.pdf; image generation; keyword data; all numbers marked EXAMPLE; theme preset name; user answers.
## Suggested edits to orchestration.json
- Stage `validate`: add `"goal": "Test the idea. Autopilot files are saved with the prefix validate- so they do not clash with pricing.md."` and in SKILL.md rule add "copy autopilot outputs into ./<slug>/ with the stage id as prefix".
- Stage `position`: replace `"saves": ["positioning.md","pricing.md"]` with `["positioning.md","pricing.md","(also) .agents/product-marketing.md"]`, and give `product-marketing` the goal "Draft from the validated idea; confirm with the person; also save to .agents/product-marketing.md". Give `pricing` goal "Start from the validate price range; one tier is fine pre-launch."
- Stage `launch-day`: set `launch` goal "Prepare a soft-launch checklist for the person to do; do not publish anything."
- Stage `growth-loop`: replace `startup-metrics-framework` with `{"skill":"startup-metrics-framework","goal":"Pre-revenue: set up a weekly sign-ups/paid/churn tracking sheet; only 3-5 metrics."}` (or a lighter skill from the final set, e.g. `kpi-dashboard` if present: check data/skills.json first).
- Orchestration schema/template: add to STATE.md template "Answers to autopilot inputs" section.

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
