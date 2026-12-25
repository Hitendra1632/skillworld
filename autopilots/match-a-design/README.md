# Build a page that matches a design

Give it a design you own and get a working page, compared with the original at three screen sizes and fixed until it matches.

**For:** developer · **Time:** 60 min · **Needs:** code execution, a terminal

## Steps

1. **webapp-testing** (anthropics): Record what the design contains and where everything sits.
2. **frontend-design** (anthropics): Build the page from the written record.
3. **webapp-testing** (anthropics): Measure the built page against the record and fix the biggest differences, three rounds at most.

## Works better connected (optional)

- **Figma**: Reads exact positions, sizes and colours from your frame. Without it: Measures a screenshot or the live page instead.
- **GitHub**: Reads your project so the page fits its setup. Without it: Builds a single HTML file.

## Done when

Every check must hold before the job counts as done:

- `rounds-recorded`: match-report.md records between 1 and 3 rounds, with the number of mismatches in each; without a browser it says 'not measured' and why, with 0 rounds. Check it by: Read the table.
- `elements-present`: Every element in design-spec.md exists in index.html. Check it by: Match spec names with data-spec attributes with python.
- `within-tolerance`: At each captured width every main element is within 8 px or 2% of its place and size in the spec, whichever is larger, or is listed as a known difference with a reason. No text wraps differently or is cut off compared with the design. Check it by: Measure element boxes in a headless browser, compare with the spec, and look at the screenshots beside the design.
- `colours-exact`: Colours match the spec exactly wherever the spec has a measured value. Check it by: Compare computed styles with the spec.
- `no-scroll-no-errors`: No sideways scrolling and no console errors at the three widths. Check it by: Load in a headless browser at 375, 768 and 1280 px.
- `rights-recorded`: design-spec.md records the rights answer on its first line. Check it by: head -n 1 design-spec.md starts 'Rights:'.

## Try it

> Run the match-a-design autopilot. It is my own design: <screenshot, Figma frame or address>.
