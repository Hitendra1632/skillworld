# Turn a long video into 3 to 5 vertical shorts

From one long talk, interview, podcast or lesson, get 3 to 5 vertical clips under 60 seconds, each opening with a hook in the first 3 seconds, plus a check report and post text.

**For:** developer · **Time:** 30 to 60 min (rendering time depends on how long the video is) · **Needs:** a terminal, AutoClip installed (uvx autoclip-mcp), FFmpeg 6.1 or newer and Python 3.10 or newer on your computer, a video you made or have the right to reuse

## Steps

1. **autoclip** (zhouxiaoka): Find out which tools are really installed and choose the path: AutoClip, or FFmpeg alone.
2. **autoclip** (zhouxiaoka): Get a timed transcript of the whole video, saved as subtitles.
3. **autoclip** (zhouxiaoka): Pick 3 to 5 self-contained moments and write each clip's start, end, hook line and title.
4. **autoclip** (zhouxiaoka): Cut the agreed moments into vertical 1080x1920 clips and save them.
5. **ffmpeg-skill** (kajisho5): Measure every clip with real tools and fix length, shape or sound where it misses.
6. **social** (coreyhaines31): Write a title, a one-line caption and a first comment for each clip, using only what the video says.

## Works better connected (optional)

- **YouTube captions**: Uses your existing captions instead of making new ones. Without it: Makes a transcript from the video, or asks you to paste one.
- **Google Drive**: Picks up the video from your folder. Without it: Asks for the file or link.

## Done when

Every check must hold before the job counts as done:

- `tools-versions-real`: tools-check.md lists the version of ffmpeg and of AutoClip with the command or tool that produced each, or says 'not installed' for each tool that did not run, and names the path used (AutoClip or FFmpeg only). Check it by: Open tools-check.md, run ffmpeg -version | head -n 1 and compare. For AutoClip, if the file says the version came from the get_version tool, accept it when the file names that tool; otherwise run autoclip --version and compare. A 'not installed' line holds if the command does not run.
- `clip-count`: The folder clips/ holds between 3 and 5 .mp4 files, or exactly the agreed count written at the top of clip-plan.md; never more than 5. Check it by: Run ls clips/*.mp4 | wc -l and grep 'agreed count:' clip-plan.md. With that line the number equals its count; without it the number is 3, 4 or 5. It is never above 5.
- `each-under-60s`: Every clip in clips/ is longer than 5 seconds and shorter than 60.0 seconds. Check it by: Run ffprobe -v error -show_entries format=duration -of csv=p=0 clips/clip-N.mp4 for each clip; every value is above 5 and below 60.
- `each-vertical`: Every clip is vertical 9:16, so its height is greater than its width (1080x1920 unless the person chose another size). Check it by: Run ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 clips/clip-N.mp4; height divided by width is 1.77 or more.
- `hook-in-first-3s`: For every clip, the hook line written in clip-plan.md is spoken in transcript.srt, or burned into the picture, within the first 3.0 seconds after the clip's start time. Check it by: For each clip, grep -n -F the hook line in transcript.srt and compare that cue's time with the start time in clip-plan.md (difference under 3 seconds), or run ffmpeg -ss 1.5 -i clips/clip-N.mp4 -frames:v 1 frame.png and open frame.png to see the hook text.
- `clips-inside-source`: Every start and end time in clip-plan.md lies inside the source length recorded in tools-check.md (the source duration, or else the end of the last subtitle), and no two clips overlap. Check it by: Read the 'source duration' or 'last subtitle ends at' line in tools-check.md and compare it with every end time in clip-plan.md; check that no start is below zero and that the ranges do not overlap.
- `audio-about-minus-14`: Every clip has an audio track with integrated loudness between -16 and -12 LUFS. Check it by: Run ffprobe -show_entries stream=codec_type -of csv=p=0 clips/clip-N.mp4 to see an audio stream, then ffmpeg -nostats -i clips/clip-N.mp4 -af loudnorm=print_format=json -f null - and read input_i; it is between -16 and -12.
- `post-text-from-transcript`: post-text.md has one '## Clip' block per clip in clips-report.md, and every number outside its '## ' heading lines also appears in transcript.srt. Check it by: Run grep -c '^## Clip' post-text.md (equals the clip count). Run grep -v '^## ' post-text.md | grep -o -E '[0-9][0-9,.]*' | sed 's/[.,]*$//' and grep -F each value in transcript.srt; every value is found, or none is printed.

## Try it

> Run the long-video-to-shorts autopilot. My long video is: <YouTube link or full file path>. I will say where I will post the clips when asked.
