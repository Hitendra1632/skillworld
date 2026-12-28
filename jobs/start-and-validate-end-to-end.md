# skillworld job: Start and validate, end to end

Workflow `start-and-validate-end-to-end`, version 1.0.0.

Take a rough idea through requirements, validation, customer interviews, competitors and a first financial model. This is several jobs in a row (2 weeks, about 45 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Write it down. Feed `idea` to rough_idea, who_its_for and problem; ask for any it does not cover, never invent.
   - Use job `prd-from-rough-idea`.
   STOP and ask: Continue, revise, or skip the next one (is it worth building?)?
2. Is it worth building?. Feed prd-from-rough-idea/idea-brief.md to idea. Ask for known_competitors and customer_notes; never invent.
   - Use job `validate-an-idea`.
   STOP and ask: Continue, revise, or skip the next one (prepare customer calls)?
3. Prepare customer calls. Feed prd-from-rough-idea/idea-brief.md to product_idea and who_to_talk_to, and the biggest risk in validate-an-idea/validation-report.md (if it exists, else ask) to biggest_doubt. Ask for anything missing, never invent.
   - Use job `customer-interview-kit`.
   STOP and ask: Continue, revise, or skip the next one (study the rivals)?
4. Study the rivals. Feed prd-from-rough-idea/idea-brief.md to my_product and validate-an-idea/competitors.md (if it exists, confirmed by the person) to competitors. Ask for focus and missing names; never invent. Skippable if they know no rivals.
   - Use job `competitor-teardown`.
   STOP and ask: Continue, revise, or skip the next one (first numbers)?
5. First numbers. Feed `business_model` and prd-from-rough-idea/idea-brief.md to business, and prices in competitor-teardown/competitor-profiles.md (if it exists) to business as labelled rival prices. Ask for numbers_i_know, cash and sales; never invent. Skippable if they have no business model yet.
   - Use job `financial-model-starter`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
