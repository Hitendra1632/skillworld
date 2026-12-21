# Customer interview kit

Get everything you need to talk to customers: a call script, an invite message, a notes sheet and a written backup questionnaire.

**For:** founder · **Time:** 35 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Write the call script: opening, questions about what people did in the past, and a close that asks who else to talk to.
2. **copywriting** (coreyhaines31): Write a short, friendly message to invite people to a call, plus a list of places to find the first 10.
3. **product-manager-toolkit** (davila7): Make a one-page notes sheet to fill in during each call so the answers can be compared later.
4. **to-questionnaire** (mattpocock): Write a short written questionnaire for people who cannot get on a call, show it and the notes sheet in full, and give the folder path and the first action.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: interview-script.md, outreach-message.md, notes-template.md, followup-questionnaire.md. Check it by: Run 'ls -l' on the output folder, or 'test -s <file>' for each of the four names; each must exist with size above 0.
- `script-question-count`: interview-script.md has 8 to 10 numbered questions and the last one asks whether anything should have been asked. Check it by: Count lines matching '^[0-9]+\.' in the questions section with grep -cE; the count must be 8 to 10, and the last numbered line must contain 'anything I should have asked'.
- `no-leftover-review-tags`: No file contains an '[added by me: keep or cut?]' tag, and every remaining '[...: to confirm]' placeholder is a deliberate one ([recording question: to confirm] or [group name: to confirm]). Check it by: Run grep -rn 'added by me' on the four files (expect no matches), then grep -rno '\[[^]]*to confirm\]' and check each match is one of the two allowed forms.
- `questions-trace-to-inputs`: Every topic in interview-script.md appears in the user's product_idea, who_to_talk_to or biggest_doubt, apart from the opening, where-it-came-in, who-else and anything-else questions. Check it by: For each numbered question, extract its topic noun and grep for it in the user's input text; list any question whose topic is not found and not one of the four exempt patterns. The list must be empty.
- `notes-match-script`: notes-template.md has exactly one block per script question, in the same order, and 45 to 60 lines in total. Check it by: Count numbered blocks in notes-template.md and compare with the count in interview-script.md; compare the number order; run 'wc -l notes-template.md' and confirm 45 to 60.
- `outreach-audience-and-length`: outreach-message.md has one email and one short DM, each ending with 'If you prefer, I can send a short written version instead.', signed [YOUR NAME], and uses the same call length in both as in the script. Check it by: grep -c 'If you prefer, I can send a short written version instead.' outreach-message.md must be 2; grep '[YOUR NAME]'; grep for minutes/'min' and confirm every call length equals the call_length input (30 if skipped) and the script's length line.
- `questionnaire-shape`: followup-questionnaire.md has 5 to 6 numbered respondent questions, and no script question numbers appear outside the section headed 'For you only: delete this section before sending'. Check it by: Count numbered questions before the 'For you only' heading with grep -cE '^[0-9]+\.' (must be 5 to 6); grep for 'script question' or 'Q[0-9]' text above that heading and expect no matches.
- `no-invented-offers`: No output file contains a pitch, gift, payment or the words 'research study', and no audience detail beyond who_to_talk_to appears in outreach-message.md. Check it by: Run grep -inE 'research study|gift|voucher|\$[0-9]|paid|reward' on the four files (expect no matches), then read outreach-message.md and confirm each audience descriptor appears in the who_to_talk_to input.

## Try it

> Run the customer-interview-kit autopilot. I am building: <describe your idea> and I want to talk to: <who>
