# Map: Land a new job

```mermaid
flowchart TD
  find_a_job["Find openings"]
  tailor_my_application["Shape the application"]
  portfolio_case_study["Show one project"]
  choose_between_job_offers["Choose an offer"]
  find_a_job -->|continue| tailor_my_application
  find_a_job -->|revise| find_a_job
  find_a_job -->|skip the next one| portfolio_case_study
  tailor_my_application -->|continue| portfolio_case_study
  tailor_my_application -->|another application| tailor_my_application
  tailor_my_application -->|revise| tailor_my_application
  tailor_my_application -->|skip the next one| choose_between_job_offers
  portfolio_case_study -->|continue| choose_between_job_offers
  portfolio_case_study -->|revise| portfolio_case_study
  portfolio_case_study -->|skip the next one| END_
  choose_between_job_offers -->|done| END_
  choose_between_job_offers -->|revise| choose_between_job_offers
  END_(["Done"])
```
