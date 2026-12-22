# Customer interview kit

Get everything you need to talk to customers: a call script, an invite message, a notes sheet and a written backup questionnaire.

**For:** founder · **Time:** 35 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Write the call script: opening, questions about what people did in the past, and a close that asks who else to talk to.
2. **copywriting** (coreyhaines31): Write a short, friendly message to invite people to a call, plus a list of places to find the first 10.
3. **product-manager-toolkit** (davila7): Make a one-page notes sheet to fill in during each call so the answers can be compared later.
4. **to-questionnaire** (mattpocock): Write a short written questionnaire for people who cannot get on a call, show it and the notes sheet in full, and give the folder path and the first action.

## Works better connected (optional)

- **Google Drive**: Uses your earlier interview notes so you don't ask twice. Without it: Starts from your idea and biggest doubt.
- **Notion**: Uses your existing notes layout. Without it: Gives you a plain notes template.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: interview-script.md, outreach-message.md, notes-template.md, followup-questionnaire.md. Check it by: Run 'ls -l' on the output folder, or 'test -s <file>' for each of the four names; each must exist with size above 0.
- `script-question-count`: interview-script.md has 8 to 10 numbered questions and the last one asks whether anything should have been asked. Check it by: Count lines matching '^[0-9]+\.' in the questions section with grep -cE; the count must be 8 to 10, and the last numbered line must contain 'anything I should have asked'.
- `no-leftover-review-tags`: No file contains an '[added by me: keep or cut?]' tag, and every remaining '[...: to confirm]' placeholder is a deliberate one ([recording question: to confirm] or [group name: to confirm]). Check it by: Run grep -rn 'added by me' on the four files (expect no matches), then grep -rno '\[[^]]*to confirm\]' and check each match is one of the two allowed forms.
- `questions-trace-to-inputs`: Every topic in interview-script.md appears in product_idea, who_to_talk_to or biggest_doubt, or is named on the 'Extra topics you approved:' line, apart from the opening, where-it-came-in, who-else and anything-else questions. Check it by: For each numbered question, find its topic in the user's input text or on the 'Extra topics you approved:' line at the end of interview-script.md; list any question whose topic is in neither and is not one of the four exempt kinds. The list must be empty.
- `notes-match-script`: notes-template.md has exactly one block per numbered script question, in the same order, and is at most 60 lines long. Check it by: Count numbered blocks in notes-template.md and compare the count and number order with interview-script.md; run 'wc -l notes-template.md' and confirm 60 or less.
- `outreach-audience-and-length`: outreach-message.md has one email and one short DM, each ending with 'If you prefer, I can send a short written version instead.', signed [YOUR NAME], with the same call length as the script's 'Call length:' line. That line matches the call_length input (30 if skipped); it may differ only if the input is under 20 or over 45 minutes. Check it by: grep -c 'If you prefer, I can send a short written version instead.' outreach-message.md must be 2; grep -F '[YOUR NAME]' outreach-message.md; grep -n 'Call length' interview-script.md and compare that number with every call length in the email and DM and with the call_length input.
- `questionnaire-shape`: followup-questionnaire.md has 5 to 6 numbered respondent questions, and no script question numbers appear outside the section headed 'For you only: delete this section before sending'. Check it by: Count numbered questions before the 'For you only' heading with grep -cE '^[0-9]+\.' (must be 5 to 6); grep for 'script question' or 'Q[0-9]' text above that heading and expect no matches.
- `no-invented-offers`: No output file says 'research study' or offers the respondent a gift or payment, outreach-message.md contains no pitch, and it names no audience detail beyond who_to_talk_to. Questions about what people paid or used in the past are allowed. Check it by: Run grep -in 'research study' on the four files (expect none). Run grep -inE 'gift|voucher|reward|paid|\$[0-9]' outreach-message.md (expect none, apart from words copied from who_to_talk_to). Read the other three files and fail only a line that offers the respondent a gift or payment. Read outreach-message.md and confirm it has no pitch and each audience descriptor is in who_to_talk_to.

## Try it

> Run the customer-interview-kit autopilot. I am building: <describe your idea> and I want to talk to: <who>
