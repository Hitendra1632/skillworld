# Simulated gate answers (fictional founder)
| Stage | Gate | Answer | Branch |
|---|---|---|---|
| numbers (1st) | Do the numbers hold up? | "fix - the model assumes 3% monthly churn but my December churn is 5.4%" | numbers (loop) |
| numbers (2nd) | Do the numbers hold up? | "yes" | story |
| story | none in orchestration.json; stopped per rule 4 | "ok, continue" | deck |
| deck (1st) | Happy with the deck? | "change - add a slide for the ask and team, and show churn honestly" | deck (loop) |
| deck (2nd) | Happy with the deck? | "happy" | data-room |
| data-room | none; stopped per rule 4 | "continue" | investor-updates |
| investor-updates | repeating stage: after first run conductor explains rhythm options | "I'll just come back each month and say 'run my raise-a-seed-round loop'" (no schedule created) | END |
Non-default branches proven: `fix` and `change`. Each looped once only.
