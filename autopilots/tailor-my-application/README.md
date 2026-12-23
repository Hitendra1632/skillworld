# Tailor your resume and cover letter to one job

Match one job post to your real experience, see the gaps plainly, and get a tailored resume and cover letter where every claim traces back to what you told it.

**For:** jobseeker · **Time:** 20 min · **Needs:** nothing

## Steps

1. **job-description-analyzer** (Paramchoudhary): Save your own words as the only source of facts.
2. **job-description-analyzer** (Paramchoudhary): Compare each requirement with your facts.
3. **resume-tailor** (Paramchoudhary): Reorder and reword your resume for this job without adding anything.
4. **cover-letter-generator** (Paramchoudhary): Write a short cover letter from the same facts.
5. **resume-tailor** (Paramchoudhary): Trace every claim back to your words.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: your-facts.md, job-match.md, resume-tailored.md, cover-letter.md and claims-check.md exist and are not empty. Check it by: Run test -s on each file.
- `met-rows-have-facts`: Every met or partly row in job-match.md names at least one F-line that exists in your-facts.md. Check it by: Read each met or partly row and grep its F number in your-facts.md.
- `no-new-numbers`: Every number in resume-tailored.md and cover-letter.md also appears in your-facts.md, apart from the date and a job title or reference copied from the job post. Check it by: grep -ohE '[0-9][0-9,.]*' resume-tailored.md cover-letter.md, strip trailing punctuation, and grep -wF each value in your-facts.md (-w so a line number like F40 does not count); read any miss.
- `claims-traced`: Every row of claims-check.md marked supported quotes a line that is in your-facts.md, and every experience bullet in resume-tailored.md has a row. Check it by: grep -F each quoted line in your-facts.md; count the bullets and find each in the table.
- `gaps-not-claimed`: No requirement marked missing in job-match.md is claimed in the resume or the letter. Check it by: For each missing row, grep its key tool or skill in resume-tailored.md and cover-letter.md and read any hit.
- `letter-length`: cover-letter.md is between 150 and 350 words. Check it by: Run wc -w cover-letter.md.
- `no-invented-score`: job-match.md gives no match percentage and no chance of getting an interview. Check it by: grep -niE '%|percent|chance|likelihood' job-match.md and read any hit; a percentage copied from the job post itself is fine.

## Try it

> Run the tailor-my-application autopilot. I will paste the job post and my resume.
