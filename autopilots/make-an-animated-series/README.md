# Make an animated series from one idea

Start with one line and get episode 1 of an animated story about a minute long, with a plan that helps keep characters the same and an ending that leads to episode 2.

**For:** creator · **Time:** 45 min, plus waiting for the clips · **Needs:** nothing to get the story, the shot plan and the prompts, to make the film: a paid plan with an AI video service that can connect to this app, for example Runway; the clips use your own credits

## Steps

1. **video** (coreyhaines31): Turn the line into a short episode that ends on a question.
2. **video** (coreyhaines31): Write down everything that must stay the same in every shot and every episode.
3. **video** (coreyhaines31): Break the episode into timed beats, in parts no longer than one clip can be.
4. **video** (coreyhaines31): Write the picture prompts and one video prompt per part.
5. **video** (coreyhaines31): Show the full price and get a yes before anything is made.
6. **video** (coreyhaines31): Make the character sheets and the empty place, and check each one.
7. **video** (coreyhaines31): Make each part once, in order.
8. **video** (coreyhaines31): Join the parts into one film and check it.
9. **social** (coreyhaines31): Write the post and set up the next episode.

## Works better connected (optional)

- **Runway**: Makes the character pictures and the clips here, with your own Runway credits. Without it: You still get the story, the shot plan and prompts to paste into any AI video app.

## Done when

Every check must hold before the job counts as done:

- `story-ends-open`: story.md has 4 to 6 numbered lines and the last one leaves a question open for the next episode. Check it by: count the numbered lines and read the last one
- `bible-complete`: series-bible.md has Characters, Place, Props and Look sections, and every prop has an exact count. Check it by: grep the four headings and read the Props section
- `beats-add-up`: In each part of beats.md the beats have no gaps or overlaps, and no part is longer than the clip limit written in the file. Check it by: compare each end time with the next start time and each part total with the limit
- `prompts-match-beats`: prompts.md has one Video prompt per part, each holds every beat id of that part, and each has a Do not show section. Check it by: count the '## Video prompt' blocks and grep the beat ids against beats.md
- `spend-approved`: budget.md starts with MODE and shows a total (or [to confirm] when the price is unknown and MODE is plan only), and the credits listed in clips.md and pictures.md are not above what the person agreed to. Check it by: add the credits used and compare with the approved total; with 'plan only' check that no credits were used
- `film-plays`: episode.mp4 plays, has a sound track and is within 2 seconds of the parts added together, or episode-check.md starts with 'FILM: not joined' or 'FILM: not made'. Check it by: ffprobe for length and audio stream; otherwise head -n 1 episode-check.md
- `every-beat-checked`: episode-check.md has one row for every beat with pass or what is off, or it starts with 'FILM: not made'. Check it by: count the rows and compare with the beats in beats.md
- `post-ready`: post.md has a caption, a Next episode line and an AI label line, and makes no claim about views or income. Check it by: read post.md

## Try it

> Run the make-an-animated-series autopilot. My idea is: <one line>.
