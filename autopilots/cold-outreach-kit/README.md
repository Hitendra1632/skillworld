# Cold outreach kit

Write the messages that start sales conversations: a clear picture of your buyer, a reason to reply, a 4-email sequence and a call script with answers to common pushback.

**For:** sales · **Time:** 40 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Write a one-page buyer picture (who they are, what sets them off, what worries them, the words they use) from only what you wrote.
2. **offers** (coreyhaines31): Pick the small first step you offer (the reason to reply) so a busy person has a reason to answer.
3. **copywriting** (coreyhaines31): Write Email 1 on day 1 and three short follow-ups on days 4, 8 and 12 (a sequence: emails sent a few days apart to the same person). Days 4 and 8 each add something new; day 12 politely closes.
4. **sales-enablement** (coreyhaines31): Write answers to the five most likely objections (the reasons people give for saying no). With a clear yes to phoning, also write a cold call opener (what you say in the first 30 seconds) and a voicemail.

## Works better connected (optional)

- **HubSpot**: Builds the buyer picture from your real deals. Without it: Uses what you say about your buyer.
- **Gmail**: Saves the emails as drafts in your mailbox. Without it: Saves the emails as text files you can copy.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: buyer-profile.md, hook-offer.md, email-sequence.md, call-script-and-objections.md. Check it by: Run ls -l in the output folder and confirm each of the four named files is listed with size greater than 0.
- `buyer-assumptions-tagged`: In buyer-profile.md, every line under Who, Sets-them-off and Worries carries the tag (assumption) unless its words appear verbatim in the user's inputs; the What you offer line equals the user's what_i_sell sentence exactly. Check it by: Open buyer-profile.md; grep -n for those three headings and check each line has '(assumption)' or a verbatim phrase from the inputs; compare the What you offer text to what_i_sell character for character.
- `hook-three-options`: hook-offer.md lists exactly 3 numbered first steps, marks one as the recommended guess, and ends with a 'Facts the emails may use' section holding one 'once they reply, you send' line per option. Check it by: grep -c '^[1-3]\.' hook-offer.md for the option count; grep -n 'Facts the emails may use' and count the 'once they reply, you send' lines (expect 3); grep -in 'recommend' to confirm one marked.
- `email-schedule-and-draft-label`: email-sequence.md starts with the line 'Drafts only. Nothing sent.', holds exactly four emails labelled day 1, 4, 8 and 12, and Email 1 body is under 100 words. Check it by: Open email-sequence.md; confirm 'Drafts only. Nothing sent.' is the top line; grep -n -i -w -E 'day (1|4|8|12)' must show all four labels; count words of the Email 1 body with wc -w on that section (must be below 100).
- `no-unmarked-placeholders-or-invented-price`: A price appears in the four files only if the user typed it in price_to_quote, except inside a word-for-word quote of what_i_sell (the What you offer line and the 'Who are you?' answer); with no typed price the cost answer is the single line [ADD PRICE]. Sender name and phone appear only if supplied, else [SENDER NAME] / [PHONE NUMBER]. Check it by: grep -n -E '[$£€][0-9]|[0-9]+ ?(USD|GBP|EUR)' across the four files; each hit must match price_to_quote or sit inside the word-for-word what_i_sell quote; grep -n '\[ADD PRICE\]' when the price was undecided or skipped.
- `no-invented-proof`: No customer name, result figure, year count or qualification about the seller appears unless it is in proof, existing_item or what_i_sell; facts about the buyer or prospect may come from target_buyer or sample_prospect, and the signature may use sender_name. With proof skipped the messages claim no track record. Check it by: grep -n -E '[0-9]+ ?(years|%|customers|clients)' across the four files and list proper names; check seller claims against proof, existing_item and what_i_sell, buyer and prospect facts against target_buyer and sample_prospect, and the signature against sender_name.
- `objections-count-and-phone-gating`: call-script-and-objections.md answers 5 objections, and contains a cold call opener and voicemail only if will_phone was a clear yes, with neither present for 'email only' or skip. Check it by: grep -c -i '^#.*objection\|^[1-5]\.' call-script-and-objections.md for 5 answers; grep -n -i 'opener\|voicemail' and compare with the will_phone input.
- `unsubscribe-and-address-markers`: email-sequence.md contains an opt-out line and a [POSTAL ADDRESS] placeholder, and no subject line starts with 'Re:' or 'Fwd:'. Check it by: grep -n -i 'unsubscribe\|opt out\|opt-out' and grep -n '\[POSTAL ADDRESS\]' email-sequence.md; grep -n -i '^subject.*\(Re:\|Fwd:\)' must return nothing.

## Try it

> Run the cold-outreach-kit autopilot. I sell: <what you sell> and I want to reach: <job title and company type>
