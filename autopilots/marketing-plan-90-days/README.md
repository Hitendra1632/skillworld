# Make a 90-day marketing plan you can actually keep

Get a short positioning note, two or three channels that fit your time and money, a week-by-week calendar, first drafts and a scoreboard.

**For:** founder · **Time:** 40 min · **Needs:** nothing: describe your business; you publish and pay for everything yourself

## Steps

1. **product-marketing** (coreyhaines31): Say clearly who you help and why they pick you.
2. **marketing-plan** (coreyhaines31): Pick a few channels you can keep up.
3. **content-strategy** (coreyhaines31): Lay out 13 weeks of actions.
4. **copywriting** (coreyhaines31): Write the first two weeks of material.
5. **xlsx** (anthropics): Make a sheet to see whether it works.
6. **doc-coauthoring** (anthropics): Tell you what to do first.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `channel-limit`: channels.md picks at most three channels and each shows weekly hours and monthly money. Check it by: Count the chosen channels and read each line.
- `within-budget`: In calendar.csv no week's hours exceed the person's weekly hours and no block of weeks 1-4, 5-8 or 9-13 spends more than the monthly money. Check it by: Sum the hours per week and money per block with a short script.
- `thirteen-weeks`: calendar.csv starts with week, channel, task, hours, money, done and covers weeks 1 to 13. Check it by: Run head -n 1 calendar.csv and list the distinct weeks.
- `no-invented-facts`: Prices, business figures and customer quotes in positioning.md and first-drafts.md come from the person's words or are marked [to confirm] or [ADD: ...]; suggested actions and week labels do not count. Check it by: Trace each figure and quote to the inputs.
- `next-clear`: next-steps.md has headings How this works, Today, Every week and Every month. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the marketing-plan-90-days autopilot. I will tell you about my business.
