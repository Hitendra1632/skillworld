# Segment: data and analytics (CSV/DB in, analysis and dashboard out)

Checked 2026-12-25. **Weighted score: 3.50 / 5.**

## 1. What the catalogue has

**How membership was decided.** By hand, from `data/skills.json` (`status: winner`, 346 skills), after a keyword search on names and descriptions. A skill counts if its main job is reading, checking, querying or interpreting data or metrics. Deck, document and design skills are not counted. Neither are ML training, Spark or pipeline skills. An autopilot counts if its input is rows or a database and its output is an analysis or report.

**Core skills: 9 of 346.**

| Skill | Score |
|---|--:|
| ab-testing | 93.8 |
| sql-optimization-patterns | 90.1 |
| startup-metrics-framework | 90.1 |
| analytics | 89.8 |
| attribution | 89.8 |
| xlsx | 87.5 |
| pandas-pro | 85.5 |
| sql-pro | 85.5 |
| data-quality-frameworks | 85.1 |

Supporting output skills: pptx 98.3, ui-ux-pro-max 93.8, doc-coauthoring 93.5, theme-factory 89.5.

The scores measure structure, adoption, freshness and safety. They do not come from running the skill (`METHODOLOGY.md`, "Known limits").

**Gap: the final set has no dashboard or charting skill.** kpi-dashboard-design (82.1), exploratory-data-analysis (81.9), matplotlib (81.9) and plotly (76.0) are all `cut-by-cap`.

**Autopilots: 5 direct.** Autopilots carry no numeric score, so step skill scores are shown.

| Autopilot | Step skills (score) | Time | How the example was run (`examples/RUN-NOTES.md`) |
|---|---|---|---|
| messy-spreadsheet-to-report | pandas-pro 85.5, xlsx 87.5, doc-coauthoring 93.5 | 30 min | pandas and openpyxl absent; workbook simulated |
| clean-a-messy-dataset | data-quality-frameworks 85.1, pandas-pro 85.5, dataset-curation 90.1 | 30 min | standard library only; approval simulated |
| data-to-board-deck | xlsx 87.5, pandas-pro 85.5, theme-factory 89.5, pptx 98.3 | 45 min | xlsx and pptx not built; no charts in the deck |
| weekly-business-report | pandas-pro 85.5, analytics 89.8, doc-coauthoring 93.5 | 20 min | no RUN-NOTES file |
| ab-test-readout | pandas-pro 85.5, ab-testing 93.8, doc-coauthoring 93.5 | 20 min | plain Python, invented numbers |

Adjacent and not counted: make-slow-queries-fast (database speed), cut-my-cloud-bill, audit-my-ads. `data/autopilots_health.json` shows 0 reported runs.

## 2. Demand evidence

**GitHub** (read through `gh api` on 2026-12-25; stars / last push):

| Repo | Stars | Last push |
|---|--:|---|
| [metabase/metabase](https://github.com/metabase/metabase) | 51,120 | 12-25 |
| [sinaptik-ai/pandas-ai](https://github.com/sinaptik-ai/pandas-ai) | 24,007 | 2025-10-28 |
| [vanna-ai/vanna](https://github.com/vanna-ai/vanna) (archived) | 23,766 | 02-02 |
| [Canner/WrenAI](https://github.com/Canner/WrenAI) | 18,635 | 12-25 |
| [Kanaries/pygwalker](https://github.com/Kanaries/pygwalker) | 16,018 | 12-23 |
| [Zafer-Liu/Data-Analysis-Agent](https://github.com/Zafer-Liu/Data-Analysis-Agent) (created April) | 2,688 | 12-24 |
| [getnao/nao](https://github.com/getnao/nao) | 2,092 | 12-25 |

Skill-specific repos are much smaller:

| Repo | Stars | Note |
|---|--:|---|
| [abdiraimov-otabek/dashboard-design-skill](https://github.com/abdiraimov-otabek/dashboard-design-skill) | 1,681 | created 2026-10-20, MIT |
| [data-goblin/power-bi-agentic-development](https://github.com/data-goblin/power-bi-agentic-development) | 1,144 | Power BI only |
| [duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) | 635 | |
| [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) | 603 | |

**Product Hunt** (2026 launches, points from the Product Hunt connector):

- [Supaboard](https://www.producthunt.com/products/supaboard-ai): 673 (Feb), 310 for 3.0 (May)
- [ChartGen AI](https://www.producthunt.com/products/ada-2): 478
- [Livedocs](https://www.producthunt.com/products/livedocs-2): 465
- [Databox](https://www.producthunt.com/products/databox): up to 427
- [Basedash for Excel](https://www.producthunt.com/products/basedash): 132
- [Upsolve AI for CSVs](https://www.producthunt.com/products/upsolve-ai): 104
- [Claude Dashboards & Motion](https://www.producthunt.com/products/claude-dashboards-motion): 265

The closest match to "CSV in, dashboard out" (Upsolve for CSVs, Basedash for Excel) scored low compared with the broader "ask your data" products.

**Reddit r/ClaudeAI: no evidence collected.** Reddit's search returned HTTP 403, and web search cannot read reddit.com. No upvote counts are claimed.

**X: no engagement numbers collected.** One [finance dashboard prompt post](https://x.com/Aiwithpoonam/status/2099108755149308230) appeared in search, but opening it returned HTTP 402. An [X article on Claude Dashboards](https://x.com/i/article/2110250601032659233) appeared in search and was not opened.

**The platform owner already does this.** [Anthropic's announcement](https://claude.com/resources/articles/dashboards-and-motion) (2026-10-08) describes Claude Dashboards: live, shareable, paid plans, beta, with warehouse and CRM sources. That page does not mention CSV upload. A [third-party hands-on](https://max.nardit.com/articles/claude-dashboards-motion-hands-on), seen only as a search summary and not opened, says an uploaded CSV works as a snapshot.

## 3. Hero autopilot: "CSV to dashboard"

**Job:** turn one export into a one-file dashboard whose every number can be checked, with three findings.

**Inputs:** a CSV or XLSX file (required), one question (optional), the period to compare (optional). If nothing else is given, it picks the measures and says which.

**Connectors:** none. Optional read-only database (the existing `database` connection). The autopilot never writes to it.

**Steps:**

1. Profile and clean a copy: pandas-pro (85.5), with xlsx (87.5) for workbooks.
2. Check the data (duplicates, gaps, incomplete periods): data-quality-frameworks (85.1).
3. Database input only, query it: sql-pro (85.5).
4. Define the measures and compute them into `numbers.csv`: analytics (89.8).
5. Build `dashboard.html`, self-contained, with no network calls: ui-ux-pro-max (93.8). Better with kpi-dashboard-design (82.1), which needs a pin.
6. Recompute every shown number from the input and write `checks.md`.

**Done means:**

- `dashboard.html` opens offline and has no external requests.
- Every number on it matches a fresh recomputation from the input.
- Input rows equal used rows plus excluded rows, with a reason for each exclusion.
- The input file hash is unchanged.
- There are at least 3 charts with titles and units.
- Each of 3 findings cites a number in `numbers.csv`.
- Partial periods are labelled.

No approval stop on the first run. Cleaning choices are listed and can be changed afterwards. This differs from the current autopilots and is needed for the 5-minute target.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Large repos and repeated Product Hunt launches. No Reddit or X numbers, and Claude has a native product. |
| Skill depth | 20% | 3 | Cleaning, SQL and metrics are covered. No charting skill is in the set, and the examples did not run the skills' own tools. |
| Judgeable "done" | 15% | 4 | Totals, row counts and hashes are exact. Whether a finding is useful or a chart is well chosen stays subjective. |
| Time to wow | 15% | 3 | One file in, one page out is plausible. Never timed; current autopilots state 20 to 45 minutes. |
| Shareability | 15% | 3 | A dashboard screenshots well, but it usually holds private business figures. A sample dataset would be needed for public sharing. |
| Low setup | 10% | 4 | No connector. Needs code execution, and the database path needs real setup. |

**Weighted total: 1.00 + 0.60 + 0.60 + 0.45 + 0.45 + 0.40 = 3.50**

## Weaknesses to weigh

- Competing with Claude Dashboards is the main risk. The defensible angle is narrower: checked numbers, a local file, no warehouse.
- "Strong tested skills for every step" is not met today. The charting step has no skill in the final set, and nothing here is tested on real user data.
- Community demand (Reddit, X) is unverified.
- Before choosing this segment: pin a charting skill, run the hero autopilot on 3 real public CSVs, and time it.
