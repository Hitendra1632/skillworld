# Map: Start and validate, end to end

```mermaid
flowchart TD
  prd_from_rough_idea["Write it down"]
  validate_an_idea["Is it worth building?"]
  customer_interview_kit["Prepare customer calls"]
  competitor_teardown["Study the rivals"]
  financial_model_starter["First numbers"]
  prd_from_rough_idea -->|continue| validate_an_idea
  prd_from_rough_idea -->|revise| prd_from_rough_idea
  prd_from_rough_idea -->|skip the next one| customer_interview_kit
  validate_an_idea -->|continue| customer_interview_kit
  validate_an_idea -->|revise| validate_an_idea
  validate_an_idea -->|skip the next one| competitor_teardown
  customer_interview_kit -->|continue| competitor_teardown
  customer_interview_kit -->|revise| customer_interview_kit
  customer_interview_kit -->|skip the next one| financial_model_starter
  competitor_teardown -->|continue| financial_model_starter
  competitor_teardown -->|revise| competitor_teardown
  competitor_teardown -->|skip the next one| END_
  financial_model_starter -->|done| END_
  financial_model_starter -->|revise| financial_model_starter
  END_(["Done"])
```
