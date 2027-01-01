# Map: From a call to a paid job

```mermaid
flowchart TD
  get_found_locally["Be found nearby"]
  answer_new_leads["Answer new calls (repeats daily)"]
  quote_a_job["Price the job (repeats for each new one)"]
  job_day_pack["Get ready for the job (repeats for each new one)"]
  chase_unpaid_invoices["Get paid (repeats weekly)"]
  reviews_to_fixes["Learn from reviews (repeats monthly)"]
  get_found_locally -->|continue| answer_new_leads
  get_found_locally -->|revise| get_found_locally
  get_found_locally -->|skip the next one| quote_a_job
  answer_new_leads -->|continue| quote_a_job
  answer_new_leads -->|revise| answer_new_leads
  answer_new_leads -->|skip the next one| job_day_pack
  answer_new_leads -.->|daily| answer_new_leads
  quote_a_job -->|continue| job_day_pack
  quote_a_job -->|revise| quote_a_job
  quote_a_job -->|skip the next one| chase_unpaid_invoices
  quote_a_job -.->|for each new one| quote_a_job
  job_day_pack -->|continue| chase_unpaid_invoices
  job_day_pack -->|revise| job_day_pack
  job_day_pack -->|skip the next one| reviews_to_fixes
  job_day_pack -.->|for each new one| job_day_pack
  chase_unpaid_invoices -->|continue| reviews_to_fixes
  chase_unpaid_invoices -->|revise| chase_unpaid_invoices
  chase_unpaid_invoices -->|skip the next one| END_
  chase_unpaid_invoices -.->|weekly| chase_unpaid_invoices
  reviews_to_fixes -->|done| END_
  reviews_to_fixes -->|revise| reviews_to_fixes
  reviews_to_fixes -.->|monthly| reviews_to_fixes
  END_(["Done"])
```
