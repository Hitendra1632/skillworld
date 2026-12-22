# EXAMPLE input (fictional)

Everything below is invented to show what to give the autopilot. The person, the file and the numbers do not exist, and no run of this autopilot is recorded here, so no example output is shown.

video_file: /Users/you/Videos/garden-talk-take3.mov (EXAMPLE path; one 9-minute talking-head recording, filmed on a phone, 16:9)

transcript_source: ElevenLabs key (EXAMPLE answer: ELEVENLABS_API_KEY is set in the shell)

cut_style: natural, but keep the pause before the punchline near the end (EXAMPLE)

extra_platform: LinkedIn (EXAMPLE; optional, skip it for just the two standard files)

## Before you start (checked, not assumed)

- `ffmpeg -version` shows 6.1 or newer, and `python3 --version` shows 3.10 or newer.
- video-use is installed with its `helpers/` folder, and ffmpeg-skill is installed as the whole repo or plugin with its `scripts/` folder. The ffmpeg-skill ZIP from skillworld holds only its SKILL.md, so clone `kajisho5/ffmpeg-skill` too.
- No ElevenLabs key? Give a word-timed JSON transcript or an .srt for this exact recording instead; a plain text transcript without times is not enough. With neither, the autopilot stops at step 1 and says what is missing; it will not make up captions. With an .srt it cuts only between subtitle cues.
- No Node.js, Remotion or AutoClip is needed: this job adds no animations.

## Files you should get (names only; contents come from a real run)

All of them go in /Users/you/Videos/edit/ (EXAMPLE path: a folder named edit next to the video).

cut-plan.md, edited-master.mp4, captions.srt, leveled-master.mp4, export-youtube.mp4, export-vertical.mp4, export-report.md (plus export-linkedin.mp4 in this example because LinkedIn was named).
