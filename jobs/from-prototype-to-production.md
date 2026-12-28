# skillworld job: From prototype to production

Workflow `from-prototype-to-production`, version 1.0.0.

Take a working prototype to a tested feature, a live deployment, a security check and, if there is one, a mobile release. This is several jobs in a row (1 week, about an hour a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Finish the feature. The one feature that must work is built and tested.
   - Use job `ship-a-feature`.
   STOP and ask: Is the feature good enough to deploy?
2. Put it online. A checked pipeline, a health check and a written way to roll back.
   - Use job `deploy-my-app`.
   STOP and ask: Deployment prepared. Go on to the security check? Nothing is deployed to production without your yes.
3. Check security. Find and fix the obvious risks before real people use it.
   - Use job `pre-launch-security-check`.
   STOP and ask: Is there a mobile app to release as well?
4. Release the mobile app. Only when there is a mobile app: build, screenshots, listing and release notes.
   - Use job `ship-a-mobile-release`.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
