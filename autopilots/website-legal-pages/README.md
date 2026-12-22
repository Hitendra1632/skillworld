# Privacy policy draft for your site or app

Get a privacy policy draft built only from what your product really collects, a plain-language summary and a checklist for a lawyer.

**For:** founder · **Time:** 30 min · **Needs:** nothing

## Steps

1. **doc-coauthoring** (anthropics): List what your product really collects, why, who else gets it and how long you keep it.
2. **privacy-policy** (phuryn): Write a privacy policy draft that matches the data map, with open points clearly marked.
3. **copy-editing** (coreyhaines31): Turn the draft into a short plain-language summary a customer could read in a minute.
4. **privacy-policy** (phuryn): List what a lawyer should check, and what you must do yourself before publishing.

## Works better connected (optional)

- **GitHub**: Finds the data your site really collects from its code. Without it: Asks which services and data you use.
- **Google Drive**: Reads your current policies. Without it: Starts from your answers.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are non-empty: data-map.md, privacy-policy-draft.md, plain-summary.md, lawyer-checklist.md. Check it by: Run ls -l in the output folder; confirm each of the four names is present with size greater than 0 bytes.
- `draft-disclaimer-first`: privacy-policy-draft.md begins with 'Draft only, not legal advice; have a lawyer review before you publish.' and ends with a 'Last updated:' line containing [ADD]. Check it by: Run head -n 3 and tail -n 3 on privacy-policy-draft.md and grep -c '^Last updated: .*\[ADD' to confirm the opening sentence and the closing line.
- `markers-only-two`: Open points in all four files use only the markers [ADD] and [to confirm]; no other bracketed placeholder such as [TBD], [INSERT] or [your ...] appears. Check it by: Run grep -noE '\[[^]]+\]' on each output file and confirm every match is exactly [ADD] or [to confirm] (markdown links excluded).
- `no-invented-facts`: Every collected data item, outside service and retention period named in the data map or policy appears in the user's inputs (product_facts, services_used); nothing is added such as cookies, analytics, watering or care schedules, or a Payment row the user did not mention. Check it by: Read the user's inputs, then list each data type, service and retention period in data-map.md and privacy-policy-draft.md and confirm each is in the inputs or marked [to confirm]/[ADD]; grep -il 'cookie' on privacy-policy-draft.md should match only if the inputs mention cookies, analytics or ads.
- `unknowns-marked`: Every input the user left as 'don't know', skipped or hedged (retention period, missing business details, unknown location or children answer) shows as [ADD] or [to confirm] in privacy-policy-draft.md, and no invented value stands in its place. Check it by: For each unknown in the user's inputs, grep the matching line in privacy-policy-draft.md, and in data-map.md where it has one (location and children have none there), and confirm it carries [ADD] or [to confirm] and no made-up value.
- `summary-carries-open-points`: plain-summary.md is about 10 lines (8 to 14 non-empty lines) and contains at least as many [ADD]/[to confirm] markers as privacy-policy-draft.md has in the parts it summarises, with no 'Last updated' counted. Check it by: Run grep -c '[^[:space:]]' plain-summary.md for the line count. Then compare grep -v '^Last updated' plain-summary.md | grep -oE '\[ADD\]|\[to confirm\]' | wc -l with grep -v '^Last updated' privacy-policy-draft.md | grep -oE '\[ADD\]|\[to confirm\]' | wc -l.
- `checklist-count-matches`: lawyer-checklist.md opens with 'N open points' where N equals the number of [ADD] and [to confirm] markers in privacy-policy-draft.md (not counting 'Last updated'), and it ends with the line starting 'Next: answer the open points here'. Check it by: Count markers with grep -v '^Last updated' privacy-policy-draft.md | grep -oE '\[ADD\]|\[to confirm\]' | wc -l (the Last updated line is already dropped; do not subtract again); compare to N from head -n 3 of lawyer-checklist.md; run tail -n 1 on it to confirm the closing line.
- `checklist-has-groups-and-path`: lawyer-checklist.md contains an absolute output-folder path (starting with /) and the three group headings 'Answer now', 'Find out then tell me' and 'Leave for the lawyer'. Check it by: Run grep -c for each of the three headings and grep -E '(^|[ `])/[^ ]+' to confirm an absolute path; run test -d on that path.

## Try it

> Run the website-legal-pages autopilot. My site or app is: <describe it and what it collects from people>
