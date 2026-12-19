# Map: Raise a seed round

```mermaid
flowchart TD
  numbers["Model and metrics"]
  story["The story"]
  deck["Investor deck"]
  data_room["Data room checklist"]
  investor_updates["Every month: investor update (repeats monthly)"]
  numbers -->|yes| story
  numbers -->|fix| numbers
  story --> deck
  deck -->|happy| data_room
  deck -->|change| deck
  data_room -->|reviewed| investor_updates
  data_room -->|later| investor_updates
  investor_updates --> END_
  investor_updates -.->|monthly| investor_updates
  END_(["Done"])
```
