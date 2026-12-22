# Churn segments

Date range: 2026-09-01 to 2026-11-30. Source: billing-export.csv. Read 15 rows, kept 12; left out 2 still active and 1 cancelled before the range.

## Segment 1: Stuck on import (6 customers)
Rule: reason mentions import, or reason is empty.
Why: 4 wrote "could not import my list". The 2 with no reason are placed here as a guess, not a finding.
Confidence: medium for the 4, low for the 2.

## Segment 2: Price (3 customers)
Rule: reason is "too expensive".
Why: all 3 gave that exact reason.
Confidence: medium; the sample is small.

## Segment 3: Failed payment (3 customers)
Rule: reason is "payment failed".
Why: all 3 show "payment failed". This is a card problem, not a decision to leave.
Confidence: high.

Total: 12. With so few customers these are leads to check, not patterns.
