# Write your self-review and prepare for the talk

Turn a year of scattered notes into proven results, a self-review in your own voice, goals for next year and notes for the talk with your manager.

**For:** everyday · **Time:** 40 min · **Needs:** nothing: rough notes about your work are enough; a calendar or old task list helps you remember

## Steps

1. **xlsx** (anthropics): Collect what you did and what came of it.
2. **doc-coauthoring** (anthropics): Pick the few points worth making.
3. **doc-coauthoring** (anthropics): Draft the review.
4. **humanizer** (blader): Make it sound like you.
5. **planning-and-task-breakdown** (addyosmani): Suggest goals for the next period.
6. **doc-coauthoring** (anthropics): Prepare what to say in the meeting.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `claims-proven`: Every result and number in self-review.md is in evidence.csv or marked [ADD]. Check it by: List the claims and numbers in self-review.md and find each in evidence.csv.
- `credit-honest`: No work marked shared, helped or unclear in evidence.csv is described in self-review.md as led or done alone. Check it by: Compare the 'my part' column with the wording for each item.
- `form-followed`: self-review.md answers every question in the form within its stated limits, where a [YOU CHOOSE] rating or an [ADD] counts as answered; with no form it has the headings What I did, What went less well, What I learned and What I want next. Check it by: Match the headings to the form or list; count each answer separately, in the unit the form states.
- `goals-labelled`: Every goal in next-goals.md is labelled as a suggestion and has a first small step. Check it by: Read each goal.
- `next-clear`: next-steps.md has headings How this works, Today, Before the meeting and After the meeting, and lists every open marker in self-review.md. Check it by: Run grep '^#' next-steps.md; compare grep -E '\[(ADD|YOU CHOOSE)' self-review.md with the list.

## Try it

> Run the write-my-self-review autopilot. I am a <job> and my review covers <months>. I will paste my notes.
