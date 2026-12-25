# Match report: skillworld home page, first screen

Measured in headless Chromium at 375, 768 and 1280 px (900 px high) against design-spec.md. A mismatch is a main element more than 8 px or 2% of the value (whichever is larger) from its place or size, or a measured colour that differs.

## Rounds

| round | mismatches found (375 / 768 / 1280) | seen on the screenshots, not counted by that rule | what changed |
|---|---|---|---|
| 1 | 0 / 0 / 0 | headline broke in the wrong place (375, 1280); "Pick your job" wrapped and was cut off (all widths); two stat labels wrapped (all widths); two sidebar badges out of place (1280) | no line wrap in buttons and stats; fixed headline break; fixed the two long sidebar labels |
| 2 | 0 / 0 / 0 | only the differences listed below | stopped: nothing left to fix within the record |

Pixels that differ from the original screenshot (a rough extra check, not the rule above):

| width | round 1 | round 2 |
|---|---|---|
| 375 | 4.02% | 0.89% |
| 768 | 2.66% | 2.45% |
| 1280 | 4.10% | 1.41% |

## Result at round 2
- All 12 elements are present with a data-spec attribute, within tolerance at every width they were captured.
- Text, background and border colours of the elements and of their measured parts match.
- No sideways scrolling, no console errors, no outside requests at the three widths.

## Still different
- **Below the first screen:** the original shows the start of the next section at 768 px (from 757 px down) and its top line at 1280 px (at 861 px). Neither is built, because the record covers the 12 elements of the first screen only. This is most of the 768 px pixel difference.
- **The rest of the page** is not built at all. The page does not scroll as the original does.
- **Icons** (logo mark, sidebar, search) are redrawn by eye; their shapes were not recorded.
- **Two small arrows** after "Workflows" and "Skills by topic" in the sidebar are missing: the record did not capture them.
- **1 to 2 px offsets** in some chips, stat columns and sidebar rows, inside tolerance.
- **Behaviour is not built:** menu, theme button, search, chips, sidebar links, dark theme, hover and focus states. These were not measured.
- **Widths other than 375, 768 and 1280** were not measured. The sidebar is set to appear from 1024 px and the tablet layout from 600 px [assumed].

Fonts are the site's own two files, embedded in index.html, so it opens on its own.

Side by side at 1280 px: compare-1280.jpg
