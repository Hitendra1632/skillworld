# Find a job and apply without getting lost

Decide what to look for, search the right job sites, weed out bad posts, reach people, and get a weekly plan that tells you what to do next.

**For:** jobseeker · **Time:** 45 min · **Needs:** nothing: you open the job sites yourself; with web search Claude can also look up public postings

## Steps

1. **job-search-brief** (ArsenOria): Turn your experience and wishes into two or three job titles to aim for.
2. **linkedin-search-plan** (ArsenOria): Show which job sites to use and give you searches to click.
3. **job-research** (ArsenOria): List real openings, or help you collect them.
4. **job-check** (pedrambuilds): Flag posts that look fake or risky before you spend time.
5. **linkedin-profile-optimizer** (Paramchoudhary): Make your online profile show up for these titles.
6. **cold-email-writer** (Paramchoudhary): Write short messages to recruiters and people who can refer you.
7. **xlsx** (anthropics): Make one sheet to follow every application.
8. **interview-prep-generator** (Paramchoudhary): Prepare the questions you are likely to get.
9. **doc-coauthoring** (anthropics): Tell you what to do next, day by day.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All nine files exist and are not empty. Check it by: Run test -s on each file.
- `openings-real`: Every opening in openings.md has a link or says it was pasted by you, and a 'checked' or 'unverified' label; with none, the file says 'No openings collected yet'. Check it by: Read each row; open 'checked' links if web access exists.
- `openings-judged`: Every opening in openings.md has keep, look closer or drop with a reason in checked-openings.md. Check it by: Match titles between the two files.
- `no-invented-facts`: profile-update.md and interview-prep.md claim no employer, number or tool for the person that is not in the resume; a tool named only in a question to prepare for, with an honest answer about the gap, is allowed. Check it by: grep -ohE '[0-9]+' on both files and find each in the resume or job-brief.md; read any miss. List numbering and question counts are not figures.
- `tracker-columns`: job-tracker.csv starts with a header row with company, title, link, status, applied on, follow up on, contact, notes. Check it by: Run head -n 1 job-tracker.csv.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Every week and If you hear nothing. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the find-a-job autopilot. I want a job as <role> in <place>. I will paste my resume.
