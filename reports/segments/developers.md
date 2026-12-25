# Segment: developers (PR review, test, ship, docs, migrations)

Checked 2026-12-25. Weighted total: **3.65 / 5**.

## 1. What the catalogue has

**How membership was decided.** Skills: final set means `status: winner` in `data/skills.json` (346). Broad segment = the `engineering`, `devops-cloud` and `security` verticals. The "core" list was picked by hand for the five jobs. Autopilots: hand-picked from `audience: developer` in `data/autopilots.json` by whether the job is review, test, ship, docs or migrate.

| Vertical | Final-set skills | Lowest | Median | Highest |
|---|--:|--:|--:|--:|
| engineering | 40 | 75.0 | 93.0 | 99.9 |
| devops-cloud | 15 | 85.5 | 87.3 | 95.9 |
| security | 15 | 82.5 | 85.5 | 90.9 |
| **Total** | **70** | | | |

Core skills for the five jobs:

| Job | Skills (score) |
|---|---|
| Review and PR | code-review-and-quality 95.9, receiving-code-review 94.9, pr 93.0, code-simplification 90.9, ponytail-review 83.6 |
| Test | systematic-debugging 99.9, test-driven-development 97.9, webapp-testing 94.5, verification-before-completion 94.1 |
| Ship | git-workflow-and-versioning 95.9, shipping-and-launch 95.9, ci-cd-and-automation 90.9, security-and-hardening 90.9 |
| Docs | documentation-and-adrs 90.9, api-and-interface-design 90.9, hads 85.1 |
| Migrations | deprecation-and-migration 90.9. No final-set database migration skill: `database-migration` 86.1 is a runner-up, `database-migrations` 86.4 is cut by cap |

Scores measure repo adoption, freshness and file structure. They do not come from running the skill (`METHODOLOGY.md`, "Known limits"). So "strong" here is not the same as "tested".

**Existing autopilots: 11.** Autopilots have no score of their own, so the figures are their step skills' scores. Downloads are the highest count seen for the plain zip in `data/usage.csv` (2026-12-19 to 12-25).

| Autopilot | Step scores | Downloads |
|---|---|--:|
| pr-review-and-cleanup | 95.9, 90.9, 93.0 | 1 |
| ship-a-feature | 87.2, 91.1, 97.9, 95.9, 93.0, 95.9 | 1 |
| bug-to-fix-with-tests | 99.9, 97.9, 94.1 | 1 |
| api-docs-from-code | 90.9, 90.9, 85.1 | 1 |
| inherit-a-codebase | 90.9, 90.0, 95.6, 93.5 | 1 |
| deploy-my-app | 87.3, 90.9, 95.9, 95.9, 87.3 | 0 |
| pre-launch-security-check | 90.0, 85.5, 90.9 | 0 |
| incident-postmortem-kit | 87.7, 90.1, 90.9 | 0 |
| make-slow-queries-fast | 90.1, 85.5, 90.1, 85.5 | 0 |
| ship-a-mobile-release | 95.9, 80.6, 81.6, 82.6, 79.6 | 0 |
| mobile-app-health-check | 95.9, 83.5, 77.4, 95.9, 97.9 | 0 |

None of them is a migration autopilot. `data/autopilots_health.json` shows zero reported runs.

## 2. Demand evidence

**GitHub (`gh api`, stars and last push):**

| Repo | Stars | Last push |
|---|--:|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 357,342 | 2026-12-23 |
| [obra/superpowers](https://github.com/obra/superpowers) | 343,587 | 2026-12-24 |
| [anthropics/skills](https://github.com/anthropics/skills) (general, not dev-only) | 212,160 | 2026-12-22 |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 160,418 | 2026-12-25 |
| [github/spec-kit](https://github.com/github/spec-kit) | 156,920 | 2026-12-24 |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 145,765 | 2026-12-25 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 126,719 | 2026-12-23 |
| [The-PR-Agent/pr-agent](https://github.com/The-PR-Agent/pr-agent) | 17,271 | 2026-12-23 |
| [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action) | 10,693 | 2026-12-24 |
| [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review) | 7,466 | 2026-12-22 |

Against that, repo searches for standalone review skills returned small repos: the top hit for "claude code review skill" had [50 stars](https://github.com/turingmindai/turingmind-code-review), and the hits for "database migration skill" had 0. Demand appears to go to big bundles and built-ins, not single-job packs.

**Surveys:**
- [LeadDev AI Code Review Report 2026](https://leaddev.com/the-ai-code-review-report-2026/) (377 respondents, partner CodeRabbit, a review vendor): 45% say review capacity is the biggest drag on delivery.
- [Sonar State of Code 2026](https://www.sonarsource.com/blog/state-of-code-developer-survey-report-the-current-reality-of-ai-coding/) (1,100+ developers, also a vendor): 96% do not fully trust AI code, 48% always verify before committing, 38% say reviewing it takes more effort than human code.

**Product Hunt (points from the Product Hunt connector):**
- [cubic](https://www.producthunt.com/posts/cubic-2?ref=mcp): 707 points, #1 of the day, 2025-04.
- [Trag](https://www.producthunt.com/posts/trag?ref=mcp): 923, #1, 2024-10.
- [Prelint](https://www.producthunt.com/posts/prelint?ref=mcp): 556, #1, 2026-07.
- [Ito, review that runs your code](https://www.producthunt.com/posts/ito-6?ref=mcp): 399, #2, 2026-08.
- [git-lrc](https://www.producthunt.com/posts/git-lrc?ref=mcp): 298, #3, 2026-02.
- [CodeRabbit v2 Review Harness](https://www.producthunt.com/posts/coderabbit-v2-review-harness?ref=mcp): 135, #8, 2026-12.
- [Claude Ship](https://www.producthunt.com/posts/claude-ship?ref=mcp): 170, #6, 2026-11.

**X:** view counts below come from web search summaries. Opening X directly returned HTTP 402, so they are unverified, and no like or upvote counts were obtained.
- [Claude Code Review announcement](https://x.com/claudeai/status/2031088171262554195): 23.6M views.
- [Comparison of built-in review options](https://x.com/delba_oliveira/status/2062203743387459836): 220.5K views.

**Reddit r/ClaudeAI: not opened.** The search tool refuses reddit.com. No Reddit evidence is included.

## 3. Hero autopilot: "Prove it before you merge"

**Job.** Take the branch you are on, find the real problems, prove each serious one with a failing test, fix what you approve, and hand back a PR description.

**Inputs.** None required in the normal case. It reads the diff against the default branch, finds the test command, and drafts the goal from commit messages for you to confirm or correct. The current `pr-review-and-cleanup` asks for four required inputs and states 30 minutes.

**Steps (skills in order):**
1. `code-review-and-quality` (95.9): findings with severity and file:line.
2. `security-and-hardening` (90.9): security pass on the changed lines only.
3. `test-driven-development` (97.9): one failing test per Critical or Required finding. A finding that no test can show is labelled "unproven". Checkpoint: you pick what to fix.
4. `verification-before-completion` (94.1): full test run after the fixes.
5. `pr` (93.0): PR description with evidence and what is still open.

**Connectors.** None required. GitHub optional (read the ticket and PR). It never pushes or posts.

**Done means:**
- Every Critical or Required finding has a file:line and either a test that fails before the fix or an "unproven: reason" line.
- Each approved fix has its test going from failing to passing.
- The final test run has no failure that the first run did not have.
- The PR description lists every unfixed finding.
- "No problems found" is a valid result, and the report states what was checked.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Large bundle repos, repeated #1 launches and two surveys on review load. Not 5: the evidence is for the market, our own downloads are 0 or 1, and Reddit was not checked. |
| Skill depth | 20% | 4 | Every hero step has a skill at 90.9 or above. Not 5: scores are structural, and database migrations have no final-set skill. |
| Judgeable "done" | 15% | 4 | Red-then-green tests and file checks are objective. A judge cannot tell what the review missed. |
| Time to wow | 15% | 3 | No setup and a real repo at hand. The 5-minute target is untested, the current version says 30 minutes, and slow or missing tests break it. |
| Shareability | 15% | 2 | The result is private code. A "found and proved a bug" summary could be shared, but it is weak next to a video or a page. |
| Low setup | 10% | 5 | Zero required connectors: a repo and a terminal. |

**Weighted total: 1.00 + 0.80 + 0.60 + 0.45 + 0.30 + 0.50 = 3.65 / 5**

## Weaknesses to weigh

- **Built-ins are the main threat.** Claude Code already ships review commands and [Claude Ship](https://www.producthunt.com/posts/claude-ship?ref=mcp), and popular packs cover the same ground for free. "Proof by failing test" is the only difference proposed here, and I have not checked that competitors lack it.
- **No pull signal from our own users yet.** One week of download data with counts of 0 or 1, and zero reported runs.
- **The existing example is a tiny invented project** (`autopilots/pr-review-and-cleanup/examples/RUN-NOTES.md`). Behaviour on a large real diff is unknown.
- **"Migrations" is the thin part.** Either drop it from the promise or add a tested database migration skill first.

## Before committing to this segment

Run the hero flow on three real branches, time it, and count how many findings are proved. That settles the time-to-wow score and the difference from built-ins.
