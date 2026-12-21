# RUN-NOTES: freelance-launch (played by Claude as conductor, fictional user Priya Nair, UX writer)
## Result
Ran all 5 stages once, gate answered "happy", resume test after stage 2. Text outputs are real; all binary or web-dependent outputs are SIMULATED. No gate loop was taken here (the 'change' loop was proven in content-engine). Nothing was sent, deployed or scheduled.
## Simulated / placeholder
- poster.pdf (outline only), proposal.docx (outline only), banner (text brief; skill is interactive and exports images).
- All results numbers, prices and the client "Ledgerly" are EXAMPLE/FICTIONAL; testimonials left as [FILL].
- NDA: shortened outline with placeholders, flagged for a lawyer.
## Broken handoffs and misfits
1. Stage `profile`: neither skill writes a profile. `portfolio-case-study-writer` is built around resume bullets for job seekers (PM/UX/engineer roles, no freelancer section); `copy-editing` edits existing copy. `profile.md` had no author: the conductor wrote it by hand. 
2. Autopilots save into `./brand-kit-output/` and `./win-a-client-output/`; the conductor says `./freelance-launch/`. `saves` entries "brand kit" and "proposals" are not filenames.
3. `brand` skill relies on node scripts and a brand-context file; autopilot tells it not to. `banner-design` asks questions and generates images; `canvas-design` needs to render PDF. Both fell back to text.
4. `interactive-portfolio` is an advice skill (patterns, a persona), not a site builder; "portfolio site files" came only because the conductor wrote one HTML page. Its examples assume job hunting for developers.
5. Stage `prices-and-terms` is `parallel: true` but `pricing` should read `offers.md` (the win-a-client autopilot orders offer then pricing). `pricing` skill is SaaS-only (tiers, per-seat); needs a goal to adapt it.
6. Stage `win-clients` repeats offers + pricing + NDA that stage 4 already made, and it needs a real prospect every week; no input for it exists in orchestration.json and nothing finds prospects. First run could only use a made-up one.
7. `draft-nda` expects named parties and jurisdiction up front; handled with placeholders.
8. Rule 8 (legal/financial disclaimer) is present in this conductor and worked.
## Suggested edits to orchestration.json
- stage `profile`: run -> [{"skill":"copywriting","goal":"Write the profile headline, about text and service list from craft and past_work."},{"skill":"portfolio-case-study-writer","goal":"Write case studies for clients (not a job hunt) from past_work."},{"skill":"copy-editing","goal":"Tighten the writing."}]  (copywriting is in the final set).
- stage `portfolio-site`: goal "Write one simple HTML page (about, selected work, services, contact) using the case studies and brand theme; do not deploy." and saves -> ["portfolio-site/index.html"].
- stage `prices-and-terms`: set "parallel": false; order offers, pricing (goal "Adapt to fixed-price service packages with three options; amounts are the person's call"), draft-nda.
- stage `win-clients`: saves -> ["win-a-client-output/proposal.md","win-a-client-output/proposal.docx"]; goal "Ask for this week's prospect; reuse offers.md and pricing.md instead of starting from zero; skip the NDA unless the client asks."
- inputs: add {"name":"target_client","ask":"Who would be your ideal first client (industry, size)?","required":false} and {"name":"hours_per_week","ask":"How many hours a week can you give this?","required":false}.
- Consider a new stage after `portfolio-site`: "lead-list" using `sales-enablement` (goal: outreach message and one-pager) so the weekly loop has prospects; or document that the person brings the prospect.

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
