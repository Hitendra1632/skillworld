# RUN-NOTES: investor-update

All 4 steps ran; two binaries (xlsx, pdf) are outlines because openpyxl and reportlab are missing. Handoffs worked, but see issues.

## Issues
1. **Step 1 startup-metrics-framework** is a reference sheet (marketplace, consumer, B2B metrics by stage), not a calculator. It lacks formulas for churn, burn multiple, runway and NRR in monthly form, so I used standard definitions. Output metrics.md carries a caution about monthly vs annual NRR.
2. **Step 1 inputs**: the autopilot's `figures` prompt asks only for "revenue, customers, cash, churn". Burn, S&M spend, gross margin and new/expansion/churned MRR were needed for CAC, payback and burn multiple.
3. **Step 2 xlsx**: the skill expects formulas rather than hardcoded values; it needs numbers from metrics.md and the raw figures, which the autopilot does list. OK.
4. **Step 3 doc-coauthoring** is a heavy interactive 3-stage workflow with reader testing; used only drafting. It also reads `highlights`, but the autopilot does not list `figures` as input, so the update's Numbers table relies on metrics.md only. Acceptable.
5. **Step 4 pdf**: docx fallback is fine. The Important disclaimer exists in the autopilot; it should also be a visible line in the PDF itself.

## Recommended autopilot.json changes
- Step collect `figures` prompt: "Paste this period's numbers: revenue/MRR, last period's MRR, new/expansion/churned MRR, customers (start, new, lost), cash, net burn, sales and marketing spend, gross margin."
- Step metrics: add "Use standard definitions (CAC, payback, burn multiple, runway, monthly logo and revenue churn); label monthly NRR as monthly; flag any metric beyond its benchmark."
- Step update: add "Do not run the full doc-coauthoring workflow; draft only. Put a 'draft for a professional to review, not advice' line at the top."
- Step pdf: add "Repeat the draft disclaimer on the page."
