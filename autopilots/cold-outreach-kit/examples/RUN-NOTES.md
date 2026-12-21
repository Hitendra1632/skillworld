# RUN-NOTES: cold-outreach-kit

All 4 steps run on an invented seller and prospect. Nothing sent; no web access.

## Issues found
- The set has no dedicated cold-email skill (sales-enablement and revops mention `cold-email` but it is not in the final set). Emails are written with copywriting, which is a page-copy skill; `how` turns it into a short-message job and bans invented proof.
- customer-research profile: the persona template asks for statistics-like detail (company size, titles). With no research, `how` marks every line a first guess.
- offers is a services/high-ticket skill, a good fit for this seller; `how` removes fake scarcity and unagreed guarantees.
- sales-enablement is huge; `how` restricts to cold call opener, voicemail and objections. Its cold-call reference was used.
- With no proof input, messages stay modest. Good, but the person should add real proof later.
- Rules for cold email differ by country; a line was added at the top of the sequence.

## Simulated
Nothing binary.

## autopilot.json changes already made
`how` on all steps; hook and emails are checkpoints; fallbacks added; 'Drafts only' line required.
