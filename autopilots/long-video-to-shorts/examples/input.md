# EXAMPLE input (fictional)

Everything below is invented to show what to give the autopilot. The video, the person and the file path do not exist, and no clip or result is shown here, because none was made.

video_source: /Users/you/Movies/elm-street-garden-talk.mp4 (an invented 38-minute talk by "Dev Okafor", a volunteer at an invented community garden, recorded on a phone and a lapel mic. You made it, so you may reuse it.)

tools_ready: not sure

platform: YouTube Shorts and Instagram Reels

topic_focus: the part about getting neighbours to turn up, and the mistake with the thank-yous

transcript: skip (make one from the video)

## What a good run gives you

A finished run leaves these files in `./long-video-to-shorts-output/`:

- `tools-check.md`: the versions of AutoClip and FFmpeg that were really printed, which path was used, and the length of the source video.
- `transcript.srt`: the timed transcript of the whole talk.
- `clip-plan.md`: 3 to 5 moments, each with start, end, hook line (copied from the transcript) and a title.
- `clips/`: `clip-1.mp4` to `clip-5.mp4` at most, each vertical and under 60 seconds. There are fewer than 3 only if you choose that or the video has too few usable moments, and `clip-plan.md` then says why.
- `clips-report.md`: for every clip, the measured length, size, loudness and the words in its first 3 seconds.
- `post-text.md`: a title, a caption and a first comment per clip, using only what the talk says.

## Needs on your computer

- AutoClip: `uvx autoclip-mcp` installs and starts it (it needs `uv`). No model key is needed in this autopilot; the agent plans the clips itself.
- FFmpeg 6.1 or newer and Python 3.10 or newer, for the checks and fixes.
- If AutoClip is missing and you would rather not install it, the autopilot cuts and crops the clips with FFmpeg alone. FFmpeg cannot download a YouTube or Bilibili link, so on that path you give the video file itself. Without a local transcript tool it asks you for an .srt file instead of inventing one.
