# Map: Launch and sell, end to end

```mermaid
flowchart TD
  launch_a_product["Plan the launch"]
  pricing_page["Set the price"]
  website_legal_pages["Legal page drafts"]
  cold_outreach_kit["Start conversations"]
  win_a_client["Win a client"]
  case_study_from_transcript["Tell a customer story"]
  launch_a_product -->|continue| pricing_page
  launch_a_product -->|revise| launch_a_product
  launch_a_product -->|skip the next one| website_legal_pages
  pricing_page -->|continue| website_legal_pages
  pricing_page -->|revise| pricing_page
  pricing_page -->|skip the next one| cold_outreach_kit
  website_legal_pages -->|continue| cold_outreach_kit
  website_legal_pages -->|revise| website_legal_pages
  website_legal_pages -->|skip the next one| win_a_client
  cold_outreach_kit -->|continue| win_a_client
  cold_outreach_kit -->|revise| cold_outreach_kit
  cold_outreach_kit -->|skip the next one| case_study_from_transcript
  win_a_client -->|continue| case_study_from_transcript
  win_a_client -->|revise| win_a_client
  win_a_client -->|skip the next one| END_
  case_study_from_transcript -->|done| END_
  case_study_from_transcript -->|revise| case_study_from_transcript
  END_(["Done"])
```
