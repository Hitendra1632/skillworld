# Ask for a raise with proof and a plan

Turn what you have done into proof, compare your pay with real sources, choose a number, and get a one-page case, messages and notes for the talk.

**For:** everyday · **Time:** 35 min · **Needs:** nothing: rough notes about your work are enough; with web search Claude can also look up public pay ranges

## Steps

1. **xlsx** (anthropics): Collect what you did and what came of it.
2. **xlsx** (anthropics): Compare your pay with real sources.
3. **doc-coauthoring** (anthropics): Choose what to ask for.
4. **copywriting** (coreyhaines31): Write a one-page case your manager can pass on.
5. **copywriting** (coreyhaines31): Write the messages to send.
6. **sales-enablement** (coreyhaines31): Prepare what to say, and answers to a no.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `claims-proven`: Every result and number about the person's work in raise-case.md and talk-notes.md is in proof.csv, in the person's own answers, or marked [ADD]. Check it by: List the claims and numbers and find each in proof.csv or the person's answers.
- `credit-honest`: No work marked shared, helped or unclear in proof.csv is described in raise-case.md as led or done alone. Check it by: Compare the 'my part' column with the wording for each item.
- `pay-sourced`: Every row in pay-sources.csv has a link or 'pasted by you', or the file says 'no source yet'; every market pay figure in the other files is in pay-sources.csv. Check it by: Read each row; trace each pay figure to pay-sources.csv or to the person's own input.
- `lowest-private`: The lowest acceptable figure or term in my-ask.md is not presented as a lowest or fallback in raise-case.md or messages.md. Check it by: Read the lowest entry in my-ask.md and search both files for it.
- `case-length`: raise-case.md is under 300 words and each draft in messages.md is under 100 words. Check it by: Count the words of raise-case.md and of each message.
- `no-bluff`: No file states another job offer unless the person said it is real. Check it by: Search every file for 'offer' and compare each mention with the person's answers.
- `next-clear`: next-steps.md has headings How this works, Today, Before the talk, After the talk and If the answer is no, and lists every open marker in my-ask.md, raise-case.md and talk-notes.md. Check it by: Run grep '^#' next-steps.md; compare grep -E '\[(ADD|YOU CHOOSE)' my-ask.md raise-case.md talk-notes.md with the list.

## Try it

> Run the ask-for-a-raise autopilot. I will tell you my job and what I have done.
