# Product demo video from your real pages

Turn a web page or web app you built into a silent product demo video where every shot is a real capture of your own pages, cut to the length you ask for.

**For:** developer · **Time:** 40 min (the render time depends on your computer) · **Needs:** code execution (a terminal on your computer), Node.js 18 or newer with npm: Remotion renders the video. Remotion is free for individuals and small teams; a larger company may need Remotion's own licence (see github.com/remotion-dev/remotion/blob/main/LICENSE.md). Without Node, a plainer ffmpeg-only video is made instead, FFmpeg and ffprobe installed and on your PATH (without them the autopilot stops after the screenshots and tells you what to install), Chrome or Chromium for the screenshots (Remotion or Playwright downloads one on first use), a page that opens from this computer without a real login: a local project or a public address

## Steps

1. **video-shotcraft** (Vincentwei1021): Plan the shots: which real page, which state, how many seconds, what the camera does.
2. **video-shotcraft** (Vincentwei1021): Take a real screenshot of every page state in the plan, with safe data.
3. **video-shotcraft** (Vincentwei1021): Cut the captures into one video that matches the plan's seconds.
4. **ffmpeg-skill** (kajisho5): Prove the video is the right length and each shot is the planned real page.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: shot-plan.md, capture-manifest.md, product-demo.mp4 and shot-check.md exist and are not empty, and the captures/ folder holds at least one PNG. Check it by: Run ls -l on the output folder (test -s for each name) and ls captures/*.png | wc -l; every file has size above 0 and the PNG count is at least 3.
- `every-shot-is-a-capture`: Every shot row in shot-plan.md has a matching row in capture-manifest.md that names a PNG in captures/ and a page URL, and no row mentions a mock-up, placeholder or lorem text. Check it by: Count shot rows in shot-plan.md and rows in capture-manifest.md (the counts are equal), run test -f on each PNG named, and run grep -n -i -E 'mock|placeholder|lorem|illustration|stock' on both files (expect no output).
- `captures-are-sharp`: Every PNG in captures/ is at least 1920 pixels wide. Check it by: Run ffprobe -v error -show_entries stream=width,height -of csv=p=0 on each captures/*.png and read the first number of each line; none is below 1920.
- `plan-adds-up-to-length`: The seconds column of shot-plan.md adds up to the length the person asked for (30 seconds if they skipped), within 0.5 seconds. Check it by: Add up the seconds column of the table with awk or by hand and compare it with the length input (or 30).
- `video-length-matches`: product-demo.mp4 lasts the stated length (30 seconds if skipped), within 0.5 seconds, at 1920x1080 or larger and 30 frames per second. Check it by: Run ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 product-demo.mp4 and compare duration, size and rate with the stated values.
- `no-blank-or-frozen-frames`: The video has no black stretch of 0.2 seconds or more and no frozen stretch of 3 seconds or more. Check it by: Run ffmpeg -i product-demo.mp4 -vf blackdetect=d=0.2,freezedetect=n=-50dB:d=3 -an -f null - 2>&1 | grep -E 'black_start|freeze_start' and expect no output.
- `each-shot-shows-its-page`: shot-check.md has one row per planned shot, each with a frame file that exists in frames/ and a yes for showing the planned capture, and it records the ffprobe numbers. Check it by: Open shot-check.md, count rows against shot-plan.md, run test -f on each frame file, then open three frames and the matching captures and confirm they show the same page; grep -c -i 'no' on the shows-page column is 0.
- `data-note-on-every-shot`: Every row of capture-manifest.md has a data note of public, invented or hidden, and none says real. Check it by: Open capture-manifest.md and read the data-note column: the number of rows with public, invented or hidden equals the number of shots, and no row says real.

## Try it

> Run the product-demo-video autopilot. The page to film is: <web address or project folder>. I will say what to show, how long, and whether the data is safe.
