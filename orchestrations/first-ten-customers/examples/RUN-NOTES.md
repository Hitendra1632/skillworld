# RUN-NOTES: first-ten-customers (simulated conductor run)
## Result
All 6 stages run. Branches: offer `happy`; proposal `another` once (ran win-a-client twice) then `review`. Resume test passed (RESUME-TEST.md). Nothing sent or published. `rework` not exercised. Lead 2 NDA and a second full autopilot output were condensed (60-line cap), so lead 2 shows only insights/proposal.
Honesty: skills read from head + key lines (customer-research, interview-me, offers, pricing, sales-enablement, lead-magnets, copywriting, to-questionnaire in full, draft-nda, revops). Not read line-by-line: long skills >300 lines. Output is condensed, not full-length.
## Broken handoffs / misfits
1. `to-questionnaire` has `disable-model-invocation: true` (user-only) and writes `to-questionnaire-<slug>.md`, not `call-questions.md`; it also interviews the person about "the send", which inverts the stage goal ("turn the buyer description into questions"). Poor fit.
2. `interview-me` is interactive and says never use in non-interactive runs; fine live, but the stage runs it right after customer-research, so Priya is asked questions twice (customer-research asks too).
3. Stage `proposal` runs an autopilot with its own input prompts (client_info, my_services) every time; the conductor does not say my_services can be reused from `offer`, so the second run re-asks. The autopilot writes to ./win-a-client-output/ and its files (pricing.md, offer.md) collide with stage 2's offer.md/pricing.md in ./first-ten-customers/. The `proposal` loop would overwrite lead 1's files unless named per lead.
4. Autopilot needs `docx` (python-docx etc.) and draft-nda: proposal.docx SIMULATED. The autopilot pricing step is told to adapt SaaS pricing; the `pricing` skill is SaaS-centred, also used in `offer` stage with no such note.
5. Stage `buyer` Mode 3 of customer-research needs real interviews/web; with no web, only Priya's hypotheses exist. Conductor has no step for actually talking to people (the first-ten goal needs that).
6. Nothing in the flow covers a CRM/tracker: `revops` assumes a CRM; with a one-person business a spreadsheet is needed. No pipeline tracker file is created before stage 6, so first run starts from nothing; leads from stage 5 are not recorded in STATE.
7. Skills read `.agents/product-marketing.md`; no stage creates it (this workflow lacks product-marketing, unlike zero-to-launch), so each skill re-asks context.
8. Rule 8 (legal drafts) is only in the conductor; NDA draft correctly carries the disclaimer line.
## Simulated
Web/competitor research, all prospects, all numbers (EXAMPLE), proposal.docx, NDA lead 2, user answers.
## Suggested edits to orchestration.json
- Stage `buyer`: add as first run item `{"skill":"product-marketing","goal":"Capture the product and buyer in .agents/product-marketing.md so later skills do not re-ask."}`.
- Stage `discovery`: replace `to-questionnaire` with `{"skill":"customer-research","goal":"Write 8-10 discovery call questions for the buyer in buyer.md (Mode 3 interview guide) and save as call-questions.md."}`; keep to-questionnaire out (user-only skill).
- Stage `proposal`: set `"saves": ["proposal-<lead name>.md","nda-<lead name>.md"]` and add a `goal` "Name every file with the lead's name; reuse my_services from offer.md".
- Stage `offer`: give `pricing` `"goal": "Adapt to a service: 2-3 flat-fee packages, no SaaS seats."`.
- Stage `pipeline-review`: add `"goal": "First run: create pipeline.md as a simple table (lead, stage, next action, date) from all leads so far, then review it."`
- Template STATE.md: add "Leads / run count" for looping stages and "Answers to autopilot inputs".

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
