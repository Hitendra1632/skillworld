# Welcome a new client

Turn a signed deal into a welcome message, the questions still open, an access list and a plan for the first 30 days.

**For:** freelancer · **Time:** 30 min · **Needs:** nothing: paste what was agreed; you send every message yourself

## Steps

1. **doc-coauthoring** (anthropics): Write down what was agreed, and what is missing.
2. **to-questionnaire** (mattpocock): Ask the client only what is still needed.
3. **doc-coauthoring** (anthropics): List the access needed, with the least that works.
4. **planning-and-task-breakdown** (addyosmani): Plan the first 30 days with owners and dates.
5. **copywriting** (coreyhaines31): Write the welcome message.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are not empty. Check it by: Run test -s on each file.
- `promises-in-scope`: Every task in kickoff-plan.md and every promise in welcome-email.md traces to an Agreed item in scope-summary.md, and each Agreed item quotes words that are in the agreement. Setup and the first meeting count when they name the S number they serve. Check it by: Match each S number, then find each quote in the agreement.
- `no-repeat-questions`: No question in client-questions.md asks for something already given in the agreement, client or already_known answers. Check it by: Read each question and search the inputs for its answer.
- `owners-and-dates`: Every row in kickoff-plan.md has an owner and a due date, a Day number, or [to confirm]. Check it by: Read each table row; no empty owner or date cell.
- `no-passwords`: No file asks the client to send a password, PIN, card or bank number. Check it by: grep -niE 'password|passcode|pin|card number|bank' *.md and read each hit.
- `welcome-short`: welcome-email.md has under 200 words in the message and says 'Draft, not sent'. Check it by: Count the words of the message; grep the line.

## Try it

> Run the client-onboarding-pack autopilot. I will paste what we agreed.
