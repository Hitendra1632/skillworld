# Map: From cold prospect to paid client

```mermaid
flowchart TD
  prospect_list_to_first_meetings["Find clients"]
  win_a_client["Win one client"]
  client_onboarding_pack["Welcome them"]
  brand_kit["Set the client's look"]
  content_week["Make a week of content (repeats weekly)"]
  ad_creative_set["Write the ads"]
  audit_my_ads["Check the ads (repeats monthly)"]
  client_results_report["Report to the client (repeats monthly)"]
  chase_unpaid_invoices["Get paid (repeats weekly)"]
  case_study_from_transcript["Tell their story"]
  prospect_list_to_first_meetings -->|continue| win_a_client
  prospect_list_to_first_meetings -->|revise| prospect_list_to_first_meetings
  prospect_list_to_first_meetings -->|skip the next one| client_onboarding_pack
  win_a_client -->|continue| client_onboarding_pack
  win_a_client -->|revise| win_a_client
  win_a_client -->|skip the next one| brand_kit
  client_onboarding_pack -->|continue| brand_kit
  client_onboarding_pack -->|revise| client_onboarding_pack
  client_onboarding_pack -->|skip the next one| content_week
  brand_kit -->|continue| content_week
  brand_kit -->|revise| brand_kit
  brand_kit -->|skip the next one| ad_creative_set
  content_week -->|continue| ad_creative_set
  content_week -->|revise| content_week
  content_week -->|skip the next one| audit_my_ads
  content_week -.->|weekly| content_week
  ad_creative_set -->|continue| audit_my_ads
  ad_creative_set -->|revise| ad_creative_set
  ad_creative_set -->|skip the next one| client_results_report
  audit_my_ads -->|continue| client_results_report
  audit_my_ads -->|revise| audit_my_ads
  audit_my_ads -->|skip the next one| chase_unpaid_invoices
  audit_my_ads -.->|monthly| audit_my_ads
  client_results_report -->|continue| chase_unpaid_invoices
  client_results_report -->|revise| client_results_report
  client_results_report -->|skip the next one| case_study_from_transcript
  client_results_report -.->|monthly| client_results_report
  chase_unpaid_invoices -->|continue| case_study_from_transcript
  chase_unpaid_invoices -->|revise| chase_unpaid_invoices
  chase_unpaid_invoices -->|skip the next one| END_
  chase_unpaid_invoices -.->|weekly| chase_unpaid_invoices
  case_study_from_transcript -->|done| END_
  case_study_from_transcript -->|revise| case_study_from_transcript
  END_(["Done"])
```
