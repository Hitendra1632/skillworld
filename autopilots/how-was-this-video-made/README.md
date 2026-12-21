# Find out how a video was made and plan your own version

Give it a video you want to learn from and get a shot list with the technique used in each shot, the sound and on-screen text, and a free-first plan to remake it with your own topic.

**For:** developer · **Time:** 20 to 40 min · **Needs:** a terminal, Python 3.10 or newer and ffmpeg installed on your computer (step 1 checks both, and asks before installing the free rea-video tool)

## Steps

1. **ffmpeg-skill** (kajisho5): Check your tools and measure the video: length, size, frame rate, audio and loudness.
2. **rea-video** (JuneYaooo): List every shot with its start and end second and the technique used to make it.
3. **rea-video** (JuneYaooo): Describe what sits on top of the pictures: captions, on-screen text, stickers, voice, music and sound effects.
4. **rea-video** (JuneYaooo): Plan how to remake each shot yourself with free tools and your own material.
5. **copy-editing** (coreyhaines31): Join everything into one short report and check it against the measured facts.

## Done when

Every check must hold before the job counts as done:

- `all-files-exist`: All five output files exist and are not empty: video-facts.md, shot-list.md, sound-and-overlays.md, remake-plan.md, how-it-was-made.md. Check it by: Run ls -l in the output folder (or test -s for each name) and confirm every file has a size above 0.
- `facts-match-ffprobe`: The duration, width, height and frame rate written in video-facts.md equal what ffprobe reports for the input video, within 0.1 seconds for duration. Check it by: Run ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 <video> and compare each value with video-facts.md.
- `shots-cover-whole-video`: The first shot in shot-list.md starts at 0 seconds, each shot starts where the previous one ends, and the last shot ends within 1 second of the video duration. Check it by: Open shot-list.md, read the start-end column row by row for gaps or overlaps, and compare the last end time with the ffprobe duration.
- `technique-and-evidence-per-shot`: Every row of the shot table in shot-list.md has a technique, a non-empty evidence cell and a confidence value of high, medium or low. Check it by: Count the table rows with grep -c '^|' shot-list.md (minus the header rows), then grep for rows with an empty cell ('| |') and rows without high, medium or low; both lists must be empty.
- `doubt-is-marked`: Every shot with confidence low, and every music or voice source that was not proven by a tool, carries a [to confirm: ...] tag that says what is missing. Check it by: Run grep -n -i 'low' shot-list.md and grep -n -i -E 'music|voice' sound-and-overlays.md; each of those lines must also contain '[to confirm:' followed by text.
- `remake-covers-every-shot`: remake-plan.md has one entry for every shot number in shot-list.md, and each entry names a route and the steps or kit needed. Check it by: Extract the shot numbers from shot-list.md and from remake-plan.md (grep -oE 'Shot [0-9]+' on both), sort -u and diff them; the lists must be identical.
- `plan-only-nothing-paid-run`: No paid generation was run: no output file contains an API key or the command remake-run, and every paid option in remake-plan.md is labelled 'paid, optional'. Check it by: Run grep -n -i -E 'remake-run|api[_-]?key|sk-[A-Za-z0-9]' on all five files (expect no output) and grep -n -i 'paid' remake-plan.md to confirm each hit says 'paid, optional'.
- `report-has-open-questions`: how-it-was-made.md has a verdict line, the shot table, a remake section and an 'Open questions' section, and every [to confirm] tag in the earlier files is listed there. Check it by: Run grep -c -F '[to confirm' on the four earlier files and on how-it-was-made.md, and grep -n -E 'Verdict|Open questions' how-it-was-made.md; the headings exist and no tag is missing from the list.

## Try it

> Run the how-was-this-video-made autopilot. My reference video is at: <path to the file>. I want to make something similar about: <your topic>.
