SIMULATED: no real month of data exists (the business is fictional, nothing was published). All numbers below are EXAMPLE placeholders to show the shape, not results.
# Monthly review, month 1 (template filled with EXAMPLE data)
## Numbers (analytics skill: compute, do not eyeball; match observation windows; findings are observations, causes are hypotheses)
| Metric | Month 1 | Note |
|---|---|---|
| Article visits | [EXAMPLE 420] | needs GA4/Search Console export |
| Trial sign-ups from content | [EXAMPLE 9] | rate = sign-ups / visits of the SAME window = [EXAMPLE 2.1%] |
| Newsletter click rate | [EXAMPLE 3%] | |
Observation (hypothesis only): the reminder-wording post got more replies than the policy post.
Gap: the `analytics` skill is about tracking plans (events, UTMs, GA4), so it fits "set up tracking for next month" better than "read this month's numbers". Output here is a tracking checklist: UTM on every newsletter and LinkedIn link; event `trial_started`; source = content.
## One test for next month (ab-testing skill: hypothesis, one variable, sample size)
Hypothesis: if the article's CTA moves from the end to after section 2, then trial clicks rise, because readers decide after seeing the cost. Primary metric: CTA click rate. Guardrail: scroll depth.
Sample-size check: at EXAMPLE 420 visits/month the test cannot reach significance; the skill says do not peek or stop early. Recommendation: run it as a 2-month before/after note, or test the newsletter subject line instead [EXAMPLE list size 300 also small]. Honest answer: traffic is too low for A/B tests yet.
