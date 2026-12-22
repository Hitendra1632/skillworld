# Inputs (MADE UP for this example)

Everything below is invented to show what to give the autopilot. "TidyLog", its README and its numbers do not exist. No run of this autopilot has been made yet, so there is no example output here: a real run saves `brag-plan.md`, `launch-draft.mp4`, `share-copy.txt`, `launch.srt` and `launch.mp4`, and the judge checks them with ffprobe and ffmpeg.

- project: "this folder" (a small command-line tool called TidyLog, README tagline: "Turn a folder of git commits into a plain-English changelog.")
- duration: 40
- tone: polished
- format: skip (landscape, 1920x1080)

What the README of the made-up project states (the only facts the video may use):

- Name: TidyLog. Install line: `npm install -g tidylog`.
- Tagline: "Turn a folder of git commits into a plain-English changelog."
- First example: `tidylog --since v1.2.0` prints a Markdown list of changes.
- Features: groups commits by type, skips merge commits, writes `CHANGELOG.md`.
- No star count, download count or speed claim is stated, so none may appear in the video or the captions.

Tools the person has: Node.js 20, FFmpeg 7.0, Python 3.12. If one were missing, the autopilot would name it and ask before installing.

## What the first checkpoint shows (shape only)

- The angle in one sentence, 3 or 4 scenes (the polished tone) whose seconds add up to 40, and a Caption lines table of at least 6 lines, kept off the scenes' own titles. The first two rows, like this (invented):

| start | end | text |
|---|---|---|
| 00:00:00 | 00:00:03 | Your commits already say what changed. |
| 00:00:03 | 00:00:08 | TidyLog turns them into a plain-English changelog. |

- A Facts list: each line names the README line it came from.
