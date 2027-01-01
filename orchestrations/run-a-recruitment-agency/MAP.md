# Map: From cold call to a placed candidate

```mermaid
flowchart TD
  prospect_list_to_first_meetings["Find client companies (repeats weekly)"]
  win_a_client["Win the client"]
  hire_someone["Write the job (repeats for each new one)"]
  shortlist_candidates["Lay out the facts (repeats for each new one)"]
  candidate_pack["Introduce the candidate (repeats for each new one)"]
  chase_unpaid_invoices["Get your fee paid (repeats weekly)"]
  prospect_list_to_first_meetings -->|continue| win_a_client
  prospect_list_to_first_meetings -->|revise| prospect_list_to_first_meetings
  prospect_list_to_first_meetings -->|skip the next one| hire_someone
  prospect_list_to_first_meetings -.->|weekly| prospect_list_to_first_meetings
  win_a_client -->|continue| hire_someone
  win_a_client -->|revise| win_a_client
  win_a_client -->|skip the next one| shortlist_candidates
  hire_someone -->|continue| shortlist_candidates
  hire_someone -->|revise| hire_someone
  hire_someone -->|skip the next one| candidate_pack
  hire_someone -.->|for each new one| hire_someone
  shortlist_candidates -->|continue| candidate_pack
  shortlist_candidates -->|revise| shortlist_candidates
  shortlist_candidates -->|skip the next one| chase_unpaid_invoices
  shortlist_candidates -.->|for each new one| shortlist_candidates
  candidate_pack -->|continue| chase_unpaid_invoices
  candidate_pack -->|revise| candidate_pack
  candidate_pack -->|skip the next one| END_
  candidate_pack -.->|for each new one| candidate_pack
  chase_unpaid_invoices -->|done| END_
  chase_unpaid_invoices -->|revise| chase_unpaid_invoices
  chase_unpaid_invoices -.->|weekly| chase_unpaid_invoices
  END_(["Done"])
```
