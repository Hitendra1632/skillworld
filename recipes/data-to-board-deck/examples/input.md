# Inputs used (ALL MADE UP for this example)

- data_file: `sales-raw.csv` (60 invented orders, Jan-Oct 2026, generated with a fixed random seed; deliberately includes 1 duplicate row, 1 missing revenue, inconsistent region spelling).
- question: "Which regions and products should we put more budget behind next year, and is Q4 on track?"
- Assumed answers to interactive questions: audience = board of a small software company; 5-6 slides; theme choice = "Modern Minimalist" (theme-factory asks the user to pick; assumed).
- Tooling note: pandas, openpyxl, python-pptx are NOT importable here (`python3 -I`), and node cannot require pptxgenjs/docx. Analysis was done with the Python standard library (csv, collections); binary outputs are .md outlines.

Note: `sales-raw.csv` in this folder is the sample input for data_file. The other files here are outputs from a past test run.
