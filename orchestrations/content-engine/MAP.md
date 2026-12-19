# Map: Content engine

```mermaid
flowchart TD
  strategy["Strategy and pillars"]
  search_foundation["Search foundation"]
  weekly_production["Every week: produce the content (repeats weekly)"]
  monthly_review["Every month: what worked (repeats monthly)"]
  strategy -->|fits| search_foundation
  strategy -->|change| strategy
  search_foundation --> weekly_production
  weekly_production --> monthly_review
  weekly_production -.->|weekly| weekly_production
  monthly_review --> END_
  monthly_review -.->|monthly| monthly_review
  END_(["Done"])
```
