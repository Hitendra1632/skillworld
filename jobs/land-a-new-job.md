# skillworld job: Land a new job

Workflow `land-a-new-job`, version 1.0.0.

Go from looking for work to choosing an offer: openings, a tailored application, one strong project story and a fair comparison of offers. This is several jobs in a row (4 weeks, about 30 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Find openings. Feed `goal` to goal and place, and `resume` to resume. Ask for limits and any posts already found; never invent an opening.
   - Use job `find-a-job`.
   STOP and ask: Continue, revise, or skip the next one (shape the application)?
2. Shape the application. The person picks one opening marked keep in find-a-job/checked-openings.md and pastes its full post as job_post (a link or a row is not the post). Feed `resume` to resume. Ask for extra_facts. Save the full post as job-post.md. Put the job title and company at the top of job-match.md. The person applies, then update find-a-job/job-tracker.csv with what they say.
   - Use job `tailor-my-application`.
   STOP and ask: Continue, make another application, revise this one, or skip the next one (show one project)?
3. Show one project. Show the met rows of tailor-my-application/job-match.md; the person picks the project that proves the most. Feed that line of `resume` to resume_bullet and the job title from job-match.md to target_role. Ask for project_facts; never fill them from the resume alone.
   - Use job `portfolio-case-study`.
   STOP and ask: Continue, revise, or skip the next one (choose an offer)?
4. Choose an offer. Needs two real offers, or one offer plus the current job if the person prefers not to wait; otherwise pause here and resume when an offer comes. Ask for offers, deadlines, savings, dependants and how long they want to stay. Show the deal-breakers in find-a-job/job-brief.md, confirm they still hold, and add them to my_situation. Openings are not offers.
   - Use job `choose-between-job-offers`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
