# Segment: Research and learning (deep research, literature review, study packs)

Assessed 2026-12-25. Weighted total: **3.35 / 5**.

## 1. What the catalogue has today

How membership was decided: I searched the names and descriptions of the 346 final-set skills (`data/skills.json`, status `winner`) and the 90 autopilots for research, paper, literature, scholar, study, quiz, flashcard, course, syllabus and source terms, then judged each hit by hand. "Core" means the main job is research or learning. Lab and ML tools filed under `science-research` (pennylane, flowkit, shap and so on) are not counted, nor is business research (competitor, customer).

**Core skills: 6**

| Skill | Score |
|---|--:|
| literature-review | 89.9 |
| paper-lookup | 89.9 |
| scholar-evaluation | 89.9 |
| syllabus | 82.6 |
| last30days | 82.4 |
| research-paper-writing | 78.0 |

Adjacent output skills (not counted): pptx 98.3, pdf 90.5, docx 91.5, presenting-conference-talks 83.7.

Gaps: the final set has no general deep-research skill (`deep-research` from affaan-m/ECC scores 81.4 but is cut by cap; the davila7 copy 69.3 is a runner-up) and no flashcard, quiz or study-guide skill. The `education` vertical has one winner.

**Core autopilots: 2.** `review-the-literature` (v1.0.2) and `research-paper`. Adjacent: `course-syllabus-and-slides` (for teachers, not learners). Autopilots carry no numeric score, so none is given. Both core ones are estimated at 60 minutes. `data/autopilots_health.json` shows zero reported runs. Their examples are not live runs: the literature-review RUN-NOTES say the outputs were hand written and the judge was not run; the research-paper example uses simulated sources.

## 2. Demand evidence

GitHub (read with `gh api` on 2026-12-25; stars / last push):

| Repo | Stars | Last push |
|---|--:|---|
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 87,519 | 2026-12-25 |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 86,784 | 2026-12-25 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 61,799 | 2026-12-25 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) (broad science pack) | 61,715 | 2026-12-21 |
| [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) | 43,239 | 2026-12-22 |
| [stanford-oval/storm](https://github.com/stanford-oval/storm) | 32,097 | 2025-09-30 |
| [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) | 31,330 | 2026-12-19 |
| [dzhng/deep-research](https://github.com/dzhng/deep-research) | 20,013 | 2026-12-24 |

Study packs are far weaker: [Calvinkub/awesome-claude-study-skills](https://github.com/Calvinkub/awesome-claude-study-skills) and [LilProff/claude-study-skills](https://github.com/LilProff/claude-study-skills) have 1 star each. These two are examples from one web search, not a full survey.

Product Hunt (launch points):
- Research: [Chirpz Agent](https://www.producthunt.com/posts/chirpz-agent) 342 (2026-01), [Webhound](https://www.producthunt.com/posts/webhound-2) 350 (2026-07), [ClawsGO Science](https://www.producthunt.com/posts/clawsgo-science) 302 (2026-11), [SciSpace API](https://www.producthunt.com/posts/scispace-api) 230 (2026-12).
- Study: [Gauth Unlimited Digital Canvas](https://www.producthunt.com/posts/gauth-unlimited-digital-canvas) 317 (2026-10), [BrainLoom](https://www.producthunt.com/posts/brainloom) 286 (2026-01), [Strater AI](https://www.producthunt.com/posts/strater-ai) 251 (2025-12), [Figy.ai](https://www.producthunt.com/posts/figy-ai) 215 (2026-01).

Hacker News (extra): [Mole, a deep research agent](https://news.ycombinator.com/item?id=49303046) 100 points; the flashcard Show HNs seen were mostly 1 to 5 points, with [one language-audio tool](https://news.ycombinator.com/item?id=48671886) at 92.

**Reddit r/ClaudeAI and X: I could not open either.** The fetch tool refuses reddit.com, and web search returned no X posts or engagement counts. No upvote figures are claimed here.

Reading: research tooling has strong developer interest. Study packs have consumer interest on Product Hunt, served by dedicated apps. Stars measure repo interest, not use of this product.

## 3. Hero autopilot: "Answer my question with sources I can check"

- **Job:** turn one question into a one-page answer in which every claim links to a real paper.
- **Inputs:** the question (required); why you need it and any limits (optional); your own PDFs or reference export (optional).
- **Steps:**
  1. `paper-lookup`: search and log each query, collect 8 to 10 papers.
  2. `literature-review`: screen, build `references.bib` and a comparison table.
  3. `scholar-evaluation`: rate how strong the evidence is per theme, including disagreements.
  4. `research-paper-writing`: write the one-page answer, a key on every claim.
- **Connectors:** none required. Zotero or a PDF folder optional. Needs web access and code execution.
- **Done means:** every DOI resolves; titles match Crossref; every claim sentence has a key that exists in the file; each paper is marked full text, abstract or title only; the search log has queries, dates and counts; fewer than 8 papers is stated up front.
- **Not included:** a self-test or flashcards. No final-set skill covers that step, so adding one means sourcing and scoring a skill first.

This is a shorter cut of `review-the-literature` (15+ papers, 60 minutes, two checkpoints). The under-5-minute target is a design goal that has not been run or timed.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Several research repos above 30k stars and active; PH launches of 200 to 350 points. No Reddit or X data, and study-skill repos are tiny. |
| Skill depth | 20% | 3 | Three 89.9 skills cover search, review and appraisal; writing is a 78 ML-paper skill being adapted. No study-pack or deep-research skill. Scores are structural, not run tests (`METHODOLOGY.md`). |
| Judgeable "done" | 15% | 4 | DOI, title, key and table checks are mechanical and already defined. Whether a claim faithfully reflects its paper is much harder to judge. |
| Time to wow | 15% | 2 | Existing autopilots say 60 minutes. A 5-minute cut is untested, and abstracts-only output may feel thin. |
| Shareability | 15% | 3 | A cited one-pager is easy to forward but looks like any AI research answer unless the verification is shown on the page. |
| Low setup | 10% | 4 | Zero connectors, but needs web access and code execution, so plain chat without them fails. |

**Weighted total:** 1.00 + 0.60 + 0.60 + 0.30 + 0.45 + 0.40 = **3.35**

## Main weaknesses

- Crowded field. My assumption, not researched here, is that built-in research modes in chat assistants are the real competitor; the edge would have to be checkable citations.
- "Research" and "study packs" are two audiences. The catalogue can serve the first partly and the second hardly at all.
- No autopilot here has a recorded live run.
- Possible source to review: Imbad0202/academic-research-skills (61.8k stars) does not appear in `sources.json`. Its license must be checked before vendoring.
