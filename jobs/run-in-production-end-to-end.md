# skillworld job: Run in production, end to end

Workflow `run-in-production-end-to-end`, version 1.0.0.

Deploy your app, check its security, speed up slow queries and cut your cloud bill, with your yes before changes. This is several jobs in a row (2 weeks, about 45 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Deploy safely. Feed `project_path` to project_path. Ask for host, health_needs and secret_names (names only, never values); never invent. No deploy or spending without an explicit yes.
   - Use job `deploy-my-app`.
   STOP and ask: Continue, revise, or skip the next one (security gaps)?
2. Security gaps. Feed `project_path` and `product_and_data` to the same inputs, with deploy-my-app/deploy-config.md as context. Ask for framework and who_is_asking; never invent.
   - Use job `security-compliance-starter`.
   STOP and ask: Continue, revise, or skip the next one (speed up queries)?
3. Speed up queries. Feed queries found in `project_path` or pasted to queries, using deploy-my-app/deploy-config.md for database context. Ask for database_kind and safe_copy; never invent. Skippable if nothing is slow.
   - Use job `make-slow-queries-fast`.
   STOP and ask: Continue, revise, or skip the next one (cut the bill)?
4. Cut the bill. Feed `project_path` to project_path with deploy-my-app/deploy-config.md as context. Ask what must not change for setup_notes (the deploy settings do not record it). Ask for billing_data and period; never invent costs. Skippable if there is no cloud bill yet.
   - Use job `cut-my-cloud-bill`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
