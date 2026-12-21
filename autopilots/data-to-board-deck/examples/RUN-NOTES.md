# RUN-NOTES: data-to-board-deck

Ran all 4 steps with made-up data. Binary files (xlsx, pptx) not built: pandas, openpyxl, python-pptx absent; node lacks pptxgenjs.

## Issues
- Handoff clean-data.xlsx -> analyse: pandas-pro is code-oriented (DataFrame ops) and assumes pandas; fine in a real environment, but nothing in the autopilot tells it to write `analysis.md` with tables and findings. Add that.
- pandas-pro never mentions charts; autopilot says "chart". Charts are not a saved output, so decks have no images.
- Step 4 theme: theme-factory requires showing theme-showcase.pdf and asking the user to pick a theme, which is an extra interactive stop beyond the autopilot's checkpoint. Also, the skill is a styling guide and the pptx step is where theme must really be applied; applying afterwards means rebuilding the deck.
- Q4 partial data: analysis must flag incomplete periods (done by hand).

## Recommended autopilot.json changes
- Step 2 instruction: "Group, summarise and write findings with tables to analysis.md; call out incomplete periods and small samples. Include suggested chart types."
- Step 4: "Ask the person to pick one of the theme-factory themes (or default to Modern Minimalist), then rebuild/restyle the deck." Or move theme choice to before step 3 and pass it into the pptx step.
- Add a note that pandas/openpyxl/python-pptx must be available, else fall back to markdown outlines and CSV.
