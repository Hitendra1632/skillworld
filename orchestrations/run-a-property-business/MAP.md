# Map: From a new tenant to a calm month

```mermaid
flowchart TD
  answer_new_leads["Answer people who want a place (repeats weekly)"]
  repair_request_to_fix["Get repairs sorted (repeats daily)"]
  rent_and_renewals["Check rent and leases (repeats monthly)"]
  receipts_to_expense_sheet["Sort the costs (repeats monthly)"]
  weekly_business_report["Read the month (repeats monthly)"]
  answer_new_leads -->|continue| repair_request_to_fix
  answer_new_leads -->|revise| answer_new_leads
  answer_new_leads -->|skip the next one| rent_and_renewals
  answer_new_leads -.->|weekly| answer_new_leads
  repair_request_to_fix -->|continue| rent_and_renewals
  repair_request_to_fix -->|revise| repair_request_to_fix
  repair_request_to_fix -->|skip the next one| receipts_to_expense_sheet
  repair_request_to_fix -.->|daily| repair_request_to_fix
  rent_and_renewals -->|continue| receipts_to_expense_sheet
  rent_and_renewals -->|revise| rent_and_renewals
  rent_and_renewals -->|skip the next one| weekly_business_report
  rent_and_renewals -.->|monthly| rent_and_renewals
  receipts_to_expense_sheet -->|continue| weekly_business_report
  receipts_to_expense_sheet -->|revise| receipts_to_expense_sheet
  receipts_to_expense_sheet -->|skip the next one| END_
  receipts_to_expense_sheet -.->|monthly| receipts_to_expense_sheet
  weekly_business_report -->|done| END_
  weekly_business_report -->|revise| weekly_business_report
  weekly_business_report -.->|monthly| weekly_business_report
  END_(["Done"])
```
