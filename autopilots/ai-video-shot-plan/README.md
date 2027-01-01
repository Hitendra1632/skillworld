# Plan AI video clips without wasting credits

Before you spend credits in an AI video generator, get a shot list, a prompt for each shot, a spending cap, a one-shot test and an edit plan.

**For:** creator · **Time:** 25 min (generating the clips is extra, in your own tool) · **Needs:** nothing to make the plan, to make the clips themselves: your own account in an AI video tool, which you operate; this autopilot generates no footage and spends nothing

## Steps

1. **video** (coreyhaines31): Break the idea into short shots that add up to the length.
2. **video** (coreyhaines31): Write one prompt for each shot that needs generating.
3. **video** (coreyhaines31): Cap the spending before anything is generated.
4. **video** (coreyhaines31): Test the hardest shot once before making the rest.
5. **copywriting** (coreyhaines31): Write the on-screen words and time them to the shots.
6. **video** (coreyhaines31): Say how to put the clips together.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: shot-list.md, prompts.md, budget.md, test-log.md, captions.srt and edit-plan.md exist and are not empty. Check it by: Run test -s on each file.
- `seconds-add-up`: The seconds in shot-list.md add up to the requested length within 1 second. Check it by: Add the seconds column with awk and compare with the length input.
- `every-shot-has-a-prompt`: prompts.md has one '## Shot' block for every row of shot-list.md whose source is generate. Check it by: Count the generate rows and grep -c '^## Shot' prompts.md; the numbers match.
- `within-budget`: In budget.md the subtotals add up to 'Total:' and Total is not above the budget (the one given, or the suggested one the person agreed to), or the cost per clip is marked [to confirm] and only try counts are given. Check it by: Recompute cost x tries per row and the sum; compare with the budget input. If unknown, grep 'to confirm' budget.md and check no price is stated.
- `prices-come-from-you`: Every price or credit figure per clip in budget.md equals the cost_per_clip the person gave. Check it by: Compare the cost-per-try column with the cost_per_clip input.
- `test-status-honest`: test-log.md starts with 'TEST: run' (with what the person reported) or 'TEST: not run' (with no result described). Check it by: Run head -n 1 test-log.md and read the rest against the person's messages.
- `captions-valid`: captions.srt cues are numbered in order, do not overlap, and the last ends no later than the requested length. Check it by: Read the cue numbers and times.
- `do-not-show`: Every '## Shot' block in prompts.md has a 'Do not show:' line. Check it by: Count grep -c '^## Shot' and grep -c 'Do not show:' in prompts.md; the numbers match.

## Try it

> Run the ai-video-shot-plan autopilot. My video idea is: <idea>. I will tell you my tool, price per clip and budget.
