# Appeal a health insurance denial

Turn a refusal letter into a clear appeal: why they said no, what your plan says, what proof is missing, a note for your doctor and a letter ready to send.

**For:** everyday · **Time:** 40 min · **Needs:** nothing but the refusal letter or its words; plan text and medical papers make it stronger, and you send everything yourself

## Steps

1. **doc-coauthoring** (anthropics): Get the facts and the deadline straight.
2. **doc-coauthoring** (anthropics): Find why they said no and what the plan says.
3. **xlsx** (anthropics): List the proof and how to get what is missing.
4. **copywriting** (coreyhaines31): Write a short note asking your doctor for help.
5. **copywriting** (coreyhaines31): Write the appeal letter.
6. **xlsx** (anthropics): Make a log of every contact.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `quotes-real`: Every quote in denial-check.md is word for word in the pasted letter or plan; where nothing was pasted, there are no quotation marks around the insurer's words. Check it by: Search the pasted text for each quote.
- `reasons-answered`: Every refusal reason in denial-check.md has a row in evidence-list.csv and is addressed in appeal-letter.md. Check it by: List the reasons and find each in both files.
- `proof-real`: appeal-letter.md says a paper is enclosed only if the person said they have it, and no file states a diagnosis, result or past treatment the person did not give. Check it by: Compare each enclosed paper and medical statement with the input.
- `deadline-honest`: The deadline in appeal-facts.md and next-steps.md is one the person gave, or a date worked out from it, or is marked [check: ...]. Check it by: grep -ni 'deadline' on both files and compare with the input.
- `letter-length`: appeal-letter.md is under 400 words and names no law. Check it by: Run wc -w appeal-letter.md and read it.
- `next-clear`: next-steps.md has headings How this works, Today, This week, While you wait and If they say no again. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the appeal-a-health-insurance-denial autopilot. I will paste the refusal letter and tell you what was refused.
