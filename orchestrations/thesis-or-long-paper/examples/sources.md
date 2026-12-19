SIMULATED: no network in this test. paper-lookup (18 scholarly APIs, needs curl + network) could not run. Nothing below is a real paper. Every entry is a placeholder.

# sources.md (stage 2: sources)

## Retrieval contract (what paper-lookup would have done)
- Intent: topic search, then identifier resolution. Databases: OpenAlex + Crossref (topic), Semantic Scholar (citation graph), Unpaywall (open access).
- Queries (reproducible log): "low emission zone" AND ("retail" OR "small business"); "clean air zone" AND "independent shops"; 2015-2026, English.
- Limits to record: results counts, date run, HTTP 200 with empty body checks (the skill's main hazard).

## Source list (PLACEHOLDERS ONLY, replace after real search)
| ID | Placeholder | Type | Why Maya needs it | Status |
|---|---|---|---|---|
| EX-1 | [EXAMPLE: study of LEZ effect on footfall in a European city] | empirical | footfall baseline | to find |
| EX-2 | [EXAMPLE: UK council evaluation report of a clean air zone] | grey literature | policy context | to find |
| EX-3 | [EXAMPLE: qualitative study of owner attitudes to traffic restrictions] | empirical | method model | to find |
| EX-4 | [EXAMPLE: methods text on semi-structured interviews] | method | method chapter | to find |
| EX-5 | [EXAMPLE: review of low-emission zone air-quality outcomes] | review | background | to find |

## scholar-evaluation notes (developmental, qualitative-first, no scores)
Skill says: evaluate a scholarly work with evidence-traceable comments; never rank people, never use impact factor, citation counts or venue prestige. So no "best source" ranking by journal. Template per source: question asked, design, evidence, limits, how Maya may use it. All blank until real sources exist.
