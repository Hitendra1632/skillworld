NOTE: The binary metrics.xlsx was NOT generated because openpyxl is not installed here (python3 -I -c 'import openpyxl' fails). This outline is the intended workbook.

# metrics.xlsx (planned)
**Sheet "Inputs"** (blue font for inputs): MRR Oct 36,500; MRR Nov 41,800; New MRR 4,300; Expansion 1,950; Churned MRR 950; Customers Oct 198; New 22; Lost 6; S&M 21,000; Gross margin 0.82; Cash 612,000; Net burn 31,000.
**Sheet "Metrics"** (live formulas, black font): MoM growth =(B2-B1)/B1; Net new MRR =New+Exp-Churn; ARR =MRR*12; Customers =Oct+New-Lost; ARPA =MRR/Customers; Logo churn =Lost/Oct; CAC =S&M/New; Payback =CAC/(ARPA*GM); LTV =ARPA*GM/Churn; LTV:CAC; Burn multiple =Burn/NetNewMRR; Runway =Cash/Burn.
**Sheet "Notes"**: assumptions, "Draft for a professional to review".
Values must match metrics.md.
