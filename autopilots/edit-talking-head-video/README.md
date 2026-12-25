# Edit a talking-head video for YouTube and vertical platforms

Cut the silences and fillers from one talking-head recording, add captions that match the words, set loudness to about -14 LUFS and export a YouTube file and a vertical file.

**For:** developer · **Time:** 30 min for a 10-minute recording · **Needs:** a terminal with FFmpeg 6.1 or newer and Python 3.10 or newer (check with: ffmpeg -version and python3 --version), video-use installed from github.com/browser-use/video-use (its helper scripts must sit next to its SKILL.md); without it the job can only run from your own timed transcript or .srt, ffmpeg-skill installed as the whole kajisho5/ffmpeg-skill repo or plugin, not the SKILL.md alone: its scripts/ folder does the loudness, captions and exports, to get the words: an ElevenLabs API key in ELEVENLABS_API_KEY (a separate hosted service, check its current free allowance), or your own timed transcript of this exact video (a JSON with start and end times for every word, or an .srt); plain text without times is not enough

## Steps

1. **video-use** (browser-use): Read the recording, get a word-level transcript and write a plain-English plan of what will be cut.
2. **video-use** (browser-use): Cut the approved silences and fillers and join the pieces without pops.
3. **video-use** (browser-use): Build captions from the spoken words, timed to the edited video.
4. **ffmpeg-skill** (kajisho5): Set the edited video's loudness to about -14 LUFS with a true peak of -1 dBTP or lower.
5. **ffmpeg-skill** (kajisho5): Export the 16:9 YouTube file with the captions as a toggleable track.
6. **ffmpeg-skill** (kajisho5): Export the 9:16 vertical file with captions burned in, and a third file if another platform was named.
7. **ffmpeg-skill** (kajisho5): Measure the finished files and write down only what was measured.

## Works better connected (optional)

- **Google Drive**: Picks up the video and transcript from your folder. Without it: Asks you to put the video file in the project folder.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All seven output files (cut-plan.md, edited-master.mp4, captions.srt, leveled-master.mp4, export-youtube.mp4, export-vertical.mp4, export-report.md) exist, are not empty, and each .mp4 opens in ffprobe without an error. Check it by: In the edit folder next to the video, run ls -l on the seven names, then ffprobe -v error -show_format on each .mp4; expect sizes above 0 and no error text.
- `silences-cut`: edited-master.mp4 contains no silence of 0.8 seconds or longer at the threshold recorded in cut-plan.md (default -35 dB), except those listed under Kept pauses in cut-plan.md. Check it by: ffmpeg -i edited-master.mp4 -af silencedetect=noise=-35dB:d=0.8 -f null - (use the plan's threshold if it names another); every silence_start must be within 1 second of a time listed under Kept pauses, so with none listed there must be no silence_start lines.
- `length-matches-plan`: edited-master.mp4 is shorter than the original recording (or the same length when cut-plan.md lists nothing to cut) and its duration is within 2 seconds of the expected new length written in cut-plan.md. Check it by: ffprobe -v error -show_entries format=duration on both videos; open cut-plan.md for the expected new length and compare.
- `captions-match-words`: The words in captions.srt, in order, equal the words of the timed transcript (or the supplied .srt) that fall inside the kept segments; no cue ends after the edited video ends and no two cues overlap. Check it by: Join the cue text of captions.srt, lowercase and strip punctuation; compare with the words in the edit folder's transcripts/ for the ranges in edl.json, or, if the person gave an .srt, with the cue text of its cues inside those ranges; compare the last cue end with the ffprobe duration of edited-master.mp4.
- `captions-on-exports`: export-youtube.mp4 has one subtitle stream with the same number of cues as captions.srt, and three frames taken from export-vertical.mp4 at cue midpoints show that cue's text burned in, inside the frame. Check it by: ffprobe -show_streams -select_streams s on export-youtube.mp4 and count cues; extract 3 frames with ffmpeg -ss <cue midpoint> -frames:v 1 from export-vertical.mp4 and open them to read the text.
- `loudness-near-14`: export-youtube.mp4 and export-vertical.mp4 each measure between -15 and -13 LUFS integrated, with a true peak at or below -1 dBTP as reported by check.py. Check it by: python3 <ffmpeg-skill>/scripts/loudness.py FILE --measure-only on each export, or ffmpeg -i FILE -af loudnorm=print_format=json -f null - ; expect input_i between -15 and -13.
- `platform-exports`: export-youtube.mp4 is 16:9 and 1280x720 or larger, export-vertical.mp4 is 9:16 and 1080x1920, both are H.264 video with AAC audio, and each has a duration within 0.5 seconds of edited-master.mp4. Check it by: ffprobe -v error -show_entries stream=codec_name,width,height -show_entries format=duration on each file; compare the numbers with the stated sizes and with edited-master.mp4.
- `report-numbers-measured`: Every duration, resolution and loudness figure in export-report.md matches the judge's own measurement within 0.5 seconds or 0.5 LU, and no figure is filled in without a measurement. Check it by: Open export-report.md; re-run ffprobe and loudness.py --measure-only on each file and compare each figure; any value labelled 'not measured' counts as honest, not as a fail.

## Try it

> Run the edit-talking-head-video autopilot on my recording: <full path to your video file>
