# Map: Work with data, end to end

```mermaid
flowchart TD
  messy_spreadsheet_to_report["Clean and report"]
  data_to_board_deck["Make the deck"]
  investor_update["Write the update"]
  messy_spreadsheet_to_report -->|continue| data_to_board_deck
  messy_spreadsheet_to_report -->|revise| messy_spreadsheet_to_report
  messy_spreadsheet_to_report -->|skip the next one| investor_update
  data_to_board_deck -->|continue| investor_update
  data_to_board_deck -->|revise| data_to_board_deck
  data_to_board_deck -->|skip the next one| END_
  investor_update -->|done| END_
  investor_update -->|revise| investor_update
  END_(["Done"])
```
