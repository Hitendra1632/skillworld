# Map: From first talk to a closed month

```mermaid
flowchart TD
  win_a_client["Win the client"]
  client_onboarding_pack["Welcome the client"]
  collect_client_documents["Collect the papers (repeats monthly)"]
  receipts_to_expense_sheet["Sort the receipts (repeats monthly)"]
  month_end_close_pack["Close the month (repeats monthly)"]
  chase_unpaid_invoices["Get your fees paid (repeats weekly)"]
  win_a_client -->|continue| client_onboarding_pack
  win_a_client -->|revise| win_a_client
  win_a_client -->|skip the next one| collect_client_documents
  client_onboarding_pack -->|continue| collect_client_documents
  client_onboarding_pack -->|revise| client_onboarding_pack
  client_onboarding_pack -->|skip the next one| receipts_to_expense_sheet
  collect_client_documents -->|continue| receipts_to_expense_sheet
  collect_client_documents -->|revise| collect_client_documents
  collect_client_documents -->|skip the next one| month_end_close_pack
  collect_client_documents -.->|monthly| collect_client_documents
  receipts_to_expense_sheet -->|continue| month_end_close_pack
  receipts_to_expense_sheet -->|revise| receipts_to_expense_sheet
  receipts_to_expense_sheet -->|skip the next one| chase_unpaid_invoices
  receipts_to_expense_sheet -.->|monthly| receipts_to_expense_sheet
  month_end_close_pack -->|continue| chase_unpaid_invoices
  month_end_close_pack -->|revise| month_end_close_pack
  month_end_close_pack -->|skip the next one| END_
  month_end_close_pack -.->|monthly| month_end_close_pack
  chase_unpaid_invoices -->|done| END_
  chase_unpaid_invoices -->|revise| chase_unpaid_invoices
  chase_unpaid_invoices -.->|weekly| chase_unpaid_invoices
  END_(["Done"])
```
