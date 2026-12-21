# RUN-NOTES: brand-kit
All 5 steps ran; step 5 produced an outline because no PDF library is available.

Issues:
- Step 1 `brand` is script/file-centric (docs/brand-guidelines.md, node scripts, sync to design tokens), not a one-shot guide writer. Output was written as brand-guide.md by hand. Recommend step prompt: "Write the guide directly to brand-guide.md; do not run scripts".
- Step 3 `theme-factory` is for styling an existing artifact and expects the user to view theme-showcase.pdf. Autopilot pass-through works but is a checkpoint-in-disguise. Recommend: "Choose the closest preset from the themes folder and say why, no showcase step".
- Step 2 and 3 overlap: visual-rules picked colours, theme-factory then picked a different preset; I reconciled by adjusting. Recommend order swap: theme (3) before visual rules (2), or have step 3 read-only validate step 2 colours.
- Step 5 `canvas-design` outputs a design-philosophy .md then a .pdf/.png; needs a PDF/PNG-capable runtime. Recommend autopilot Output list `poster.pdf` as "poster.pdf (or poster.md outline if no PDF tools)" and add a fallback line.
- Step 4 banner-design asks for platform and quantity; autopilot supplies neither. Recommend inputs `banner_platforms` (optional).
