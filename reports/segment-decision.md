# Which segment to focus on

Judged 2026-12-25 from the eight reports in `reports/segments/`.

**Result: a tie at 3.80 between Documents and office work and Founders and solo builders. I lean to Documents, weakly.** No segment has a timed run or a real user run, and the tie depends on one judgment call of mine (founders' shareability, below).

## Ranking

Weights: Demand 25, Skill depth 20, Judgeable 15, Time to wow 15, Shareability 15, Low setup 10. An asterisk marks a score I changed.

| Rank | Segment | Demand | Depth | Judge | Wow | Share | Setup | Total | Author's total |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 1= | Documents and office work | 4 | 4 | 4 | 3 | 3 | 5 | **3.80** | 3.80 |
| 1= | Founders and solo builders | 4 | 4* | 4 | 3 | 3* | 5 | **3.80** | 3.75 |
| 3= | Developers | 4 | 4 | 4 | 3 | 2 | 5 | **3.65** | 3.65 |
| 3= | Marketing and content | 4 | 4 | 4 | 3 | 2 | 5 | **3.65** | 3.65 |
| 5= | Data and analytics | 4 | 3 | 4 | 3 | 3 | 5* | **3.60** | 3.50 |
| 5= | Media and video | 4 | 3 | 4 | 3 | 3 | 5* | **3.60** | 3.50 |
| 7= | Research and learning | 4 | 3 | 4 | 2 | 3 | 5* | **3.45** | 3.35 |
| 7= | Sales and outreach | 4 | 3 | 4 | 3 | 2 | 5 | **3.45** | 3.45 |

The whole field spans 0.35. Demand and Judgeable are 4 everywhere, so 40% of the weight does not separate anyone.

## Corrections

1. **Low setup: Data, Research and Media, 4 to 5.** The criterion is zero or one connector, and all three heroes need none. Documents and Developers got 5 while also needing code execution or a repo. The same rule now applies to all.
2. **Founders, Skill depth 3 to 4.** Every hero step has a final-set skill at 88.0 or higher (checked in `data/skills.json`). Developers and Marketing got 4 on that footing. "Not tested on output" is true of all of them.
3. **Founders, Shareability 4 to 3.** A launch page is public, but nothing shows people post it as a tool's output. Marketing marked the same kind of text 2 for that reason; founders has a visual page, so 3.

Judgments I left alone:

- **Demand.** Developers has the best evidence (two vendor-backed surveys, both confirmed), but it is still market evidence, like everyone's. A 5 there would need a 5 elsewhere too.
- **Time to wow.** Nothing was timed. Research stays at 2 because its hero screens and verifies 8 to 10 papers.
- **Competition** (built-in Claude features, funded products) is not one of the six criteria, so no score carries it. It is a risk below.

## What I checked

| Segment | Claims re-checked | Result |
|---|---|---|
| Documents | ppt-master stars; Chronicle 2.0 points; pptx score; example built no .pptx | All confirmed (86,872; 712; 98.3) |
| Founders | marketingskills stars; GTM Co-Founder launch; real-run table empty | Confirmed (68,416; 391, #1). It is a GTM skills pack. |
| Developers | superpowers stars; LeadDev and Sonar surveys; cubic launch | Confirmed (343,588; 45% of 377; 96% and 38%; 707) |
| Marketing | humanizer and claude-repurpose stars; Postiz points | Confirmed (84,360; 186; 1,156 and 525) |
| Data | Anthropic Dashboards article; Supaboard points; no charting skill in final set | Confirmed. Partial caveat: `ui-ux-pro-max` has chart-selection data and `pptx` covers native charts. |
| Media | video repo stars; Clueso points; no thumbnail or caption skill | Confirmed. Clueso's July 2025 launch also scored 1,291. |
| Research | repo stars; Chirpz Agent points; 60-minute autopilots with made-up examples | Confirmed, with one weakness: `last30days` (87,519) searches social sites, not papers, and should not count toward academic research demand. |
| Sales | Needle launch; `cold-email` cut by cap; Anthropic sales plugin | Confirmed (307, #3). The plugin has 30+ sales skills, so first-party competition is stronger than the report says. |

Two further findings:

- **Data report:** the `analytics` skill it uses for "define the measures" is a marketing-tracking skill (setting up and auditing analytics). That step is weaker than its 89.8 suggests, which supports the 3.
- **Documents report:** understates competition. Claude already creates xlsx, pptx, docx and pdf on paid plans, with cleaning and charts ([announcement](https://claude.com/blog/create-files)). The four core skills are Anthropic's own, the ones behind that feature. They are dependable, and they give us no edge by themselves.

### Not verified

- Any Reddit or X demand, in any segment. All X view counts quoted in the reports remain unconfirmed.
- Time to wow, for every segment. No hero autopilot has been run or timed.
- Output quality of any skill. Catalogue scores measure structure, adoption, freshness and safety.
- Whether stars are inflated, or mean use.
- Claims outside the ones in the table, including Hacker News points and most Product Hunt launches.

## Recommendation: Documents, narrowed to "spreadsheet to trusted board pack"

Why this side of the tie:

- "Done" is the most mechanical: row counts and totals either recompute or do not.
- It is a repeat job. A product launch is rare.
- An autopilot with 8 checks already exists (`autopilots/data-to-board-deck`).

Against it: plain Claude does much of this, and the existing example never built a real .xlsx or .pptx. If you value being different from built-in Claude more than repeat use, pick Founders.

**Runner-up: Founders and solo builders.** Its hero is a "launch kit" (page, Product Hunt listing, X thread, pitch). Its example completed all seven steps on a made-up product, though with gaps and no .pptx. Its risks are free marketing packs and a 7-step run that may not fit in 5 minutes.

## Hero autopilot: "Numbers in, board pack out"

Tighten `data-to-board-deck`; do not add a new one.

**Job:** turn one spreadsheet and one question into a short deck and a one-page summary whose numbers can be checked.

**Inputs:** one .xlsx or .csv, and the question or decision. A target is optional. Ship a sample file so a first run needs nothing.

**Steps:**

| # | Skill | Does |
|--:|---|---|
| 1 | `xlsx` | Cleans a copy and logs every change |
| 2 | `pandas-pro` | Computes totals and findings into `analysis.md`, flags partial periods and small samples |
| 3 | `pptx` | Builds 5 slides with native charts and speaker notes, using a default theme |
| 4 | `doc-coauthoring` | Writes the one-page summary |

`theme-factory` moves out of the main run. It asks the user to pick a theme, which adds a stop; offer it afterwards. No mid-run checkpoint; list assumptions at the end.

**Connectors:** none. Google Drive optional, read-only. Drop Stripe from the first run. Needs code execution.

**Done:**

- `deck.pptx` and `summary.md` exist and open.
- The input file is unchanged, and clean rows equal input rows minus logged removals.
- Every number in the deck, notes and summary recomputes from the cleaned data.
- Every chart is a native PowerPoint chart whose values match that data.
- Each slide title states a finding.
- The first line answers the question, or says "cannot answer yet" and why.
- Unconfirmed figures are marked `[to confirm]`.
- A missing library is reported, not silently replaced with a markdown stand-in.

## What would change the decision

Do this first: run both heroes on three real inputs each, time them, and ask the owners whether they would use the output unedited.

| If | Then |
|---|---|
| The deck run takes well over 5 minutes, or cannot build a real .pptx where users are | Founders, if its run is faster |
| Plain Claude with one prompt produces an equally correct deck | Drop Documents; it has no edge |
| You score founders' launch page as 4 on shareability, as its author did | Founders leads alone at 3.95 |
| Time to wow is scored by tool work (text only 4, one pass 3, multi-loop 2) with Documents, Founders and Developers at 2 and Marketing at 4 | Marketing leads at 3.80; Documents and Founders fall to 3.65 |
| Founders produce posted launch kits | Founders |
| Reddit or X checks show clearly stronger demand for one segment | A 5 in demand adds 0.25 and settles it |

The third and fourth rows matter most: reasonable scoring choices change the leader. Treat this ranking as a shortlist of Documents and Founders (with Marketing close), to be settled by timed runs.
