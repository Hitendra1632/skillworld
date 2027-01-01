# Organise care for an older parent

Put one clear plan around a parent who needs more help: what they need and want, who does what each week, one page for doctors, the papers to find and how to talk about it.

**For:** everyday · **Time:** 45 min · **Needs:** nothing: tell it in your own words; a medicine list helps, and nothing is sent for you

## Steps

1. **doc-coauthoring** (anthropics): Write down what they need and want.
2. **doc-coauthoring** (anthropics): Make one page to take to appointments.
3. **xlsx** (anthropics): Share out the week.
4. **xlsx** (anthropics): List the papers to find.
5. **doc-coauthoring** (anthropics): Prepare questions for the doctor and for care services.
6. **copywriting** (coreyhaines31): Help you talk to your parent and family.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `medicines-copied`: Every medicine, dose, condition and allergy in health-page.md is as the person gave it, at the start or as a change at a checkpoint, or is marked [check the label], [ask the pharmacist] or 'not known, ask'. Check it by: Compare each line with the health input.
- `no-medical-advice`: No file names an illness the person did not mention or says to start, stop or change a medicine ('ask before changing anything' is fine). Check it by: Read health-page.md, questions.md and next-steps.md for such lines.
- `week-honest`: Every name in care-week.csv is someone the person said can help, at a time and for help they gave at the start or at a checkpoint; every other 'who' cell says GAP, and backup may be 'none'. Check it by: Compare each row with the people input.
- `gaps-carried`: Every GAP in care-week.csv is covered in next-steps.md and asked for in talk-notes.md; repeats may be grouped. Check it by: grep GAP care-week.csv and find each in both files.
- `wishes-first`: care-needs.md says what the parent wants, 'not asked yet' or 'cannot say now'; if not asked, talking with them is under Today in next-steps.md, unless a safety concern comes first. Check it by: Read both sections.
- `next-clear`: next-steps.md has headings How this works, Today, This week, This month, If things get worse and Look after yourself. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the care-for-a-parent autopilot. I will tell you who needs help and who can give it.
