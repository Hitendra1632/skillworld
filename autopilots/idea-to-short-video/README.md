# Idea to vertical short video

Start with one idea and finish with a 20 to 60 second vertical video drawn in code (or a playable preview if tools are missing), captions, and upload text.

**For:** creator · **Time:** 30 min (plus render time on your computer) · **Needs:** nothing to get the script, shot list, captions, playable preview page and upload text, for an MP4 file: a tool that can run commands (such as Claude Code), Node.js 18 or newer, FFmpeg and Chrome, all free (without them you get the preview page and no video file), no paid service or key; the pictures are drawn in code, not filmed or AI-generated footage

## Steps

1. **content-strategy** (coreyhaines31): Turn the idea into one promise for one viewer, built around your own take.
2. **content-strategy** (coreyhaines31): Collect the facts the video needs, each with where it came from.
3. **copywriting** (coreyhaines31): Write the spoken words, scene by scene.
4. **video** (coreyhaines31): Decide what is on screen in every scene, and time the captions.
5. **video** (coreyhaines31): Write the subtitle file from the approved script.
6. **javascript-animation** (iart-ai): Draw the 1080x1920 animation as one web page you can play, and show a still of every scene.
7. **javascript-animation** (iart-ai): Make the MP4 if this computer can, and say honestly if it cannot.
8. **social** (coreyhaines31): Write everything you need to upload it yourself.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: brief.md, research-notes.md, script.md, shot-list.md, captions.srt, animation.html, video-status.md and upload-pack.md exist and are not empty. Check it by: Run test -s on each of the eight files.
- `facts-have-sources`: Every 'Facts:' line in script.md holds only ids found in research-notes.md, 'YOU' or 'none', no listed id is a '[to confirm]' row, and every number on a 'Voice:' line also appears in research-notes.md. Check it by: Run grep '^Facts:' script.md and match each id to a row; run grep '^Voice:' script.md | grep -oE '[0-9][0-9,.]*' and grep -F each value (without trailing punctuation) in research-notes.md.
- `your-take-in-script`: script.md has at least one 'Facts: YOU' scene, or brief.md contains the line 'Your take: none given' and upload-pack.md says no personal take is included. Check it by: Run grep -c '^Facts:.*YOU' script.md; if 0, grep 'none given' brief.md and read the 'Before you post' part of upload-pack.md.
- `timing-adds-up`: The seconds in shot-list.md add up to the length in brief.md (or to its 'Agreed length' line), within 2 seconds, and that length is between 20 and 60 seconds, with scene 1 ending at 3.0 seconds or earlier. Check it by: Add the seconds column with awk and compare with the length or 'Agreed length:' line, and read scene 1's end time.
- `captions-match-script`: captions.srt has numbered, non-overlapping cues, its words equal the words of the 'Voice:' lines in order, and its last cue ends within 2 seconds of the video length. Check it by: Join the caption text lines and the Voice lines (strip 'Voice:', squeeze spaces) and diff them; read the cue times in order.
- `page-is-self-contained`: animation.html has a 1080 by 1920 canvas, defines window.draw, window.FRAMES and window.FPS, and loads nothing from the internet. Check it by: grep for '1080', '1920', 'window.draw', 'window.FRAMES', 'window.FPS'; grep -nE '(src|href)=.https?:|url\(.?https?:|fetch\(|@import' animation.html prints nothing.
- `video-status-is-true`: video-status.md starts with 'VIDEO: made' or 'VIDEO: not made'. If made, video.mp4 is 1080x1920 and lasts the video length within 2 seconds. If not made, there is no .mp4 in the folder and the file names the missing tool or reason. Check it by: Run head -n 1 video-status.md. Made: ffprobe -v error -show_entries format=duration:stream=width,height video.mp4. Not made: ls *.mp4 finds nothing, and read the reason.
- `upload-pack-complete`: upload-pack.md has Title (100 characters or fewer), Description, Thumbnail brief, AI disclosure and Before you post sections, and does not say anything was uploaded or published. Check it by: Run grep -n '^## ' upload-pack.md, count the title line's characters with wc -m, and grep -niE 'uploaded|published' upload-pack.md and read any hit.

## Try it

> Run the idea-to-short-video autopilot. My idea is: <your idea>. My own take is: <what you have seen or think>.
