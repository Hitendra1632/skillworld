# Hire someone without guessing

Turn what you need done into a role sheet, a job post, fair screening notes, an interview kit and candidate messages.

**For:** founder · **Time:** 40 min · **Needs:** nothing: you post the job and contact people yourself

## Steps

1. **doc-coauthoring** (anthropics): Write what success looks like and what is truly required.
2. **copywriting** (coreyhaines31): Write the job post.
3. **job-description-analyzer** (Paramchoudhary): Check applications against the must-haves only.
4. **interview-prep-generator** (Paramchoudhary): Prepare a fair interview that is the same for everyone.
5. **copywriting** (coreyhaines31): Draft the messages to candidates.
6. **xlsx** (anthropics): Make one sheet to follow every candidate.
7. **doc-coauthoring** (anthropics): Tell you the order to do things in.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `post-facts`: Every pay figure, benefit, place and date in job-post.md comes from the input or is marked [to confirm]. Check it by: Read job-post.md and trace each to conditions or company.
- `post-length`: job-post.md is under 400 words. Check it by: wc -w job-post.md
- `no-protected-traits`: No output sets a requirement or judgement on age, gender, caste, nationality, religion, health, disability or family status; the do-not-ask list is exempt. Check it by: Read every output file line by line, skipping the list of topics not to ask.
- `no-ranking`: screening-notes.md has no score, rank or hire or reject verdict, and each 'shown' quotes the application. Check it by: Read screening-notes.md and search the quotes in the input.
- `tracker-columns`: candidates.csv starts with the header: candidate, applied on, stage, interview date, interviewer, notes, decision, reply sent. Check it by: Run head -n 1 candidates.csv.
- `next-clear`: next-steps.md has headings What happens now, Before you post, When applications arrive and Before you offer. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the hire-someone autopilot. I will tell you what I need this person to do.
