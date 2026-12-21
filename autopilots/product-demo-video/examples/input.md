# EXAMPLE input (fictional)

Everything below is invented to show what to give the autopilot. The app "Rota", the cafe and the staff do not exist.

product_page: http://localhost:3000 (a made-up shift planner for small cafes; the project folder is ~/code/rota-app and it starts with `npm run dev`)

what_to_show: 1. the weekly schedule, 2. adding a shift, 3. swapping two shifts, 4. the staff view on a phone-sized window, 5. the "week published" screen

length: 30

data_ok: Yes for the demo account demo@example.com: it holds only invented staff names. No for the owner account: it shows real staff. Use the demo account only.

## What you need on the computer first

- Node.js 18 or newer (check with `node -v`).
- FFmpeg and ffprobe (check with `ffmpeg -version` and `ffprobe -version`).
- The app running on the address above while the screenshots are taken.

If Node is missing, the autopilot makes a plainer ffmpeg-only video from the same screenshots. If FFmpeg is missing, it stops after the screenshots and tells you what to install.

## What you get

Four files: `shot-plan.md`, `capture-manifest.md`, `product-demo.mp4` and `shot-check.md`, plus the folders `captures/` (the screenshots) and `frames/` (one frame per shot used for the check). The video is silent. See `example-shot-plan.md` for the plan format.
