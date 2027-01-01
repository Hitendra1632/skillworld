# Test a camera move in free 3D before you pay for AI video

Describe a shot and get a simple 3D version you can change for free, then a grey guide video and a prompt to use once in your AI video app.

**For:** developer · **Time:** 30 min · **Needs:** a terminal with Node.js 18 or newer, Chrome, Edge or Chromium, the free three package and FFmpeg; Claude checks both and asks before downloading anything, to make the final clip: your own account in an AI video app that accepts a reference video; this autopilot spends nothing

## Steps

1. **video** (coreyhaines31): Turn the idea into 3 or 4 timed camera moments.
2. **threejs-materials-lighting** (gamedev-skills): Build the shot with simple 3D shapes.
3. **webapp-testing** (anthropics): Put 16 moments of the shot on one picture.
4. **webapp-testing** (anthropics): Check each moment, fix what is wrong and show the person.
5. **webapp-testing** (anthropics): Make the plain grey guide video.
6. **video** (coreyhaines31): Write the one prompt for the final clip.
7. **video** (coreyhaines31): Say honestly whether the guide saves money.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: shot-plan.md, scene.html, sheet.png, move-check.md, guide.mp4, final-prompt.md and cost-check.md exist and are not empty. Check it by: run test -s on each file
- `times-add-up`: The moments in shot-plan.md have no gaps or overlaps and add up to the asked length. Check it by: compare each end with the next start and add the seconds
- `sheet-checked`: move-check.md has 16 lines and every line says the main subject is visible or names the planned moment when it is not. Check it by: count the lines and compare with sheet.png
- `guide-right-length`: guide.mp4 is within 0.1 seconds of the asked length, has the asked shape and has no sound track. Check it by: ffprobe duration, width, height and streams
- `guide-is-grey`: guide.mp4 has no colour. Check it by: ffmpeg signalstats on sampled frames; SATMAX is near 0
- `prompt-matches`: final-prompt.md uses the same moments and times as shot-plan.md and has a Do not show line. Check it by: compare the times and grep the line
- `cost-is-honest`: cost-check.md shows both prices with their source, or marks them [to confirm] and gives no number. Check it by: read the table and open the source

## Try it

> Run the test-my-camera-move autopilot. My shot is: <what happens and what the camera does>.
