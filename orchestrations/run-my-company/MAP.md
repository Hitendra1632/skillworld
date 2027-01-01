# Map: Run my whole company

```mermaid
flowchart TD
  set_up["Set up the first three jobs"]
  morning_brief["Read the morning brief (repeats daily)"]
  weekly_business_report["Read the week (repeats weekly)"]
  quarter_plan["Plan the quarter (repeats quarterly)"]
  investor_update["Update investors (repeats monthly)"]
  content_week["Write the week's content (repeats weekly)"]
  audit_my_ads["Check the ads (repeats monthly)"]
  prospect_list_to_first_meetings["Find new customers (repeats weekly)"]
  answer_new_leads["Answer new questions (repeats daily)"]
  win_a_client["Make an offer (repeats when needed)"]
  client_onboarding_pack["Welcome a new client (repeats when needed)"]
  project_status_desk["Check every project (repeats weekly)"]
  customer_support_desk["Answer customers (repeats daily)"]
  reviews_to_fixes["Learn from reviews (repeats monthly)"]
  win_back_churned_customers["Win customers back (repeats monthly)"]
  chase_unpaid_invoices["Get paid (repeats weekly)"]
  bills_to_approve["Check the bills (repeats weekly)"]
  cash_forecast["Look at the cash ahead (repeats weekly)"]
  month_end_close_pack["Close the month (repeats monthly)"]
  hire_someone["Hire someone (repeats when needed)"]
  new_hire_onboarding["Welcome a new colleague (repeats when needed)"]
  deadline_watch["Watch the deadlines (repeats monthly)"]
  set_up -->|continue| morning_brief
  set_up -->|revise| set_up
  morning_brief -->|weekly-business-report| weekly_business_report
  morning_brief -->|quarter-plan| quarter_plan
  morning_brief -->|investor-update| investor_update
  morning_brief -->|content-week| content_week
  morning_brief -->|audit-my-ads| audit_my_ads
  morning_brief -->|prospect-list-to-first-meetings| prospect_list_to_first_meetings
  morning_brief -->|answer-new-leads| answer_new_leads
  morning_brief -->|win-a-client| win_a_client
  morning_brief -->|client-onboarding-pack| client_onboarding_pack
  morning_brief -->|project-status-desk| project_status_desk
  morning_brief -->|customer-support-desk| customer_support_desk
  morning_brief -->|reviews-to-fixes| reviews_to_fixes
  morning_brief -->|win-back-churned-customers| win_back_churned_customers
  morning_brief -->|chase-unpaid-invoices| chase_unpaid_invoices
  morning_brief -->|bills-to-approve| bills_to_approve
  morning_brief -->|cash-forecast| cash_forecast
  morning_brief -->|month-end-close-pack| month_end_close_pack
  morning_brief -->|hire-someone| hire_someone
  morning_brief -->|new-hire-onboarding| new_hire_onboarding
  morning_brief -->|deadline-watch| deadline_watch
  morning_brief -->|add another job| set_up
  morning_brief -->|stop| END_
  morning_brief -.->|daily| morning_brief
  weekly_business_report -->|done| morning_brief
  weekly_business_report -->|change it| weekly_business_report
  weekly_business_report -.->|weekly| weekly_business_report
  quarter_plan -->|done| morning_brief
  quarter_plan -->|change it| quarter_plan
  quarter_plan -.->|quarterly| quarter_plan
  investor_update -->|done| morning_brief
  investor_update -->|change it| investor_update
  investor_update -.->|monthly| investor_update
  content_week -->|done| morning_brief
  content_week -->|change it| content_week
  content_week -.->|weekly| content_week
  audit_my_ads -->|done| morning_brief
  audit_my_ads -->|change it| audit_my_ads
  audit_my_ads -.->|monthly| audit_my_ads
  prospect_list_to_first_meetings -->|done| morning_brief
  prospect_list_to_first_meetings -->|change it| prospect_list_to_first_meetings
  prospect_list_to_first_meetings -.->|weekly| prospect_list_to_first_meetings
  answer_new_leads -->|done| morning_brief
  answer_new_leads -->|change it| answer_new_leads
  answer_new_leads -.->|daily| answer_new_leads
  win_a_client -->|done| morning_brief
  win_a_client -->|change it| win_a_client
  win_a_client -.->|when needed| win_a_client
  client_onboarding_pack -->|done| morning_brief
  client_onboarding_pack -->|change it| client_onboarding_pack
  client_onboarding_pack -.->|when needed| client_onboarding_pack
  project_status_desk -->|done| morning_brief
  project_status_desk -->|change it| project_status_desk
  project_status_desk -.->|weekly| project_status_desk
  customer_support_desk -->|done| morning_brief
  customer_support_desk -->|change it| customer_support_desk
  customer_support_desk -.->|daily| customer_support_desk
  reviews_to_fixes -->|done| morning_brief
  reviews_to_fixes -->|change it| reviews_to_fixes
  reviews_to_fixes -.->|monthly| reviews_to_fixes
  win_back_churned_customers -->|done| morning_brief
  win_back_churned_customers -->|change it| win_back_churned_customers
  win_back_churned_customers -.->|monthly| win_back_churned_customers
  chase_unpaid_invoices -->|done| morning_brief
  chase_unpaid_invoices -->|change it| chase_unpaid_invoices
  chase_unpaid_invoices -.->|weekly| chase_unpaid_invoices
  bills_to_approve -->|done| morning_brief
  bills_to_approve -->|change it| bills_to_approve
  bills_to_approve -.->|weekly| bills_to_approve
  cash_forecast -->|done| morning_brief
  cash_forecast -->|change it| cash_forecast
  cash_forecast -.->|weekly| cash_forecast
  month_end_close_pack -->|done| morning_brief
  month_end_close_pack -->|change it| month_end_close_pack
  month_end_close_pack -.->|monthly| month_end_close_pack
  hire_someone -->|done| morning_brief
  hire_someone -->|change it| hire_someone
  hire_someone -.->|when needed| hire_someone
  new_hire_onboarding -->|done| morning_brief
  new_hire_onboarding -->|change it| new_hire_onboarding
  new_hire_onboarding -.->|when needed| new_hire_onboarding
  deadline_watch -->|done| morning_brief
  deadline_watch -->|change it| deadline_watch
  deadline_watch -.->|monthly| deadline_watch
  END_(["Done"])
```
