# Launch video for your project

Turn your project's own code or website into a 30 to 60 second 1080p launch video with captions, music and post-ready share text, using only what the project really says.

**For:** developer · **Time:** 60 min · **Needs:** a terminal with Node.js 18+ (for npx), FFmpeg 6.1+ and Python 3.10+, all free; Claude checks each one first, names any that is missing and asks before installing anything. A headless Chromium browser is also used for rendering (free; fetched only with your OK). No paid service or account is needed.

## Steps

1. **brag** (latent-spaces): Read the project, pick the angle, and write a beat-by-beat storyboard whose scenes add up to the length asked for, plus a timed list of caption lines. Hands on a plan every later step follows.
2. **brag** (latent-spaces): Build the composition from the plan and render it at full size. Hands on a video file with picture and music, before captions.
3. **brag** (latent-spaces): Write the short text to post with the video. Hands on share-copy.txt.
4. **ffmpeg-skill** (kajisho5): Turn the plan's caption lines into a timed subtitle file that fits the real length of the draft. Hands on launch.srt.
5. **ffmpeg-skill** (kajisho5): Burn the captions into the picture, set the loudness and write the final file. Hands on launch.mp4, checked.

## Works better connected (optional)

- **GitHub**: Reads the real product so the video shows what exists. Without it: Works from your description and screenshots.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are non-empty: brag-plan.md, launch-draft.mp4, share-copy.txt, launch.srt and launch.mp4. Check it by: Run ls -l in the output folder (or test -s on each file) and confirm all five names are present with size above 0.
- `length-30-to-60s`: launch.mp4 is between 30 and 60 seconds long and within 2 seconds of the length the person asked for. Check it by: Run ffprobe -v error -show_entries format=duration -of csv=p=0 launch.mp4 and compare the number with 30, 60 and the requested duration.
- `at-least-1080p`: launch.mp4 has an H.264 video stream whose short side is at least 1080 pixels and long side at least 1920 (1920x1080 landscape or 1080x1920 vertical), unless the person chose square, which must be at least 1080x1080. Check it by: Run ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,pix_fmt -of csv=p=0 launch.mp4 and compare with the chosen format.
- `captions-file-valid`: launch.srt has at least 6 numbered cues in time order with no overlap, every cue ends before the video does, and no cue has more than 2 lines. Check it by: Read launch.srt with a short python3 script that parses the times; compare the last end time with the ffprobe duration of launch.mp4.
- `captions-burned-in`: The caption text of at least 3 different cues is visible in a frame of launch.mp4 taken inside that cue, and is not in the same frame of launch-draft.mp4. Check it by: For 3 cues run ffmpeg -ss <cue midpoint> -i launch.mp4 -frames:v 1 f.png (and the same on launch-draft.mp4), then open both images and compare the text in the bottom band.
- `no-placeholder-frames`: launch.mp4 has no black stretch longer than 0.5 s, no frozen stretch longer than 3 s, and no unfilled placeholder text (lorem ipsum, TODO, TBD, Your Title, Coming soon) in brag-plan.md, launch.srt, share-copy.txt or the sampled frames. Words that are the project's own copy are allowed. Check it by: Run ffmpeg -i launch.mp4 -vf blackdetect=d=0.5,freezedetect=n=-50dB:d=3 -an -f null - and confirm no detections; run grep -n -w -E 'TODO|TBD' brag-plan.md launch.srt share-copy.txt and grep -n -i -w -E 'lorem|your title|coming soon' on the same files (ignore matches that are the project's own copy); open a contact sheet of launch.mp4 with one frame every 5 seconds.
- `facts-match-project`: Every number and named claim in the caption text of launch.srt, in share-copy.txt, and in the on-screen text and Facts list of brag-plan.md appears in the project's own files (for a website, in source-copy.txt) or in what the person typed; timings, sizes and tempo do not count. Each Facts entry names its source file or page URL, and no email address or secret key value appears in the plan, captions or share text. Check it by: List the numbers and named claims from the cue text (not cue numbers or time lines), share-copy.txt, the storyboard's on-screen text and the Facts list; search for each with grep -r -i -F in the project files (not in launch-video-output/), or in launch-video-output/source-copy.txt for a website. Run grep -n -i -E '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}|sk-[a-z0-9_-]{16,}|ghp_[a-z0-9]{20,}|AKIA[0-9A-Z]{16}|(api[_-]?key|token|secret|password) *[=:] *[a-z0-9_-]{16,}' brag-plan.md launch.srt share-copy.txt and confirm no match.
- `loudness-14-lufs`: If the video has music, its integrated loudness is -14 LUFS plus or minus 2; if the person chose no music, the file has no audio stream or a silent one. Check it by: Run ffmpeg -i launch.mp4 -af loudnorm=print_format=json -f null - and read input_i from the output, or ffprobe -show_streams -select_streams a launch.mp4 for the no-music case.

## Try it

> Run the launch-video autopilot. The project is: <this folder, or a website address>. Make it <40> seconds long.
