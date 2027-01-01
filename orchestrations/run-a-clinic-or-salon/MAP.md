# Map: From a full phone to a full diary

```mermaid
flowchart TD
  get_found_locally["Be found nearby"]
  front_desk_day["Run the front desk (repeats daily)"]
  cut_no_shows["Stop missed visits (repeats monthly)"]
  reviews_to_fixes["Learn from reviews (repeats monthly)"]
  weekly_business_report["Read the week (repeats weekly)"]
  get_found_locally -->|continue| front_desk_day
  get_found_locally -->|revise| get_found_locally
  get_found_locally -->|skip the next one| cut_no_shows
  front_desk_day -->|continue| cut_no_shows
  front_desk_day -->|revise| front_desk_day
  front_desk_day -->|skip the next one| reviews_to_fixes
  front_desk_day -.->|daily| front_desk_day
  cut_no_shows -->|continue| reviews_to_fixes
  cut_no_shows -->|revise| cut_no_shows
  cut_no_shows -->|skip the next one| weekly_business_report
  cut_no_shows -.->|monthly| cut_no_shows
  reviews_to_fixes -->|continue| weekly_business_report
  reviews_to_fixes -->|revise| reviews_to_fixes
  reviews_to_fixes -->|skip the next one| END_
  reviews_to_fixes -.->|monthly| reviews_to_fixes
  weekly_business_report -->|done| END_
  weekly_business_report -->|revise| weekly_business_report
  weekly_business_report -.->|weekly| weekly_business_report
  END_(["Done"])
```
