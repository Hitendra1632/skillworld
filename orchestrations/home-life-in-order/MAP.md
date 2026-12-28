# Map: Get my home life in order

```mermaid
flowchart TD
  clear_my_inbox["Clear the inbox"]
  household_budget["Sort out the money"]
  cancel_unused_subscriptions["Cancel what is not used"]
  plan_my_week["Plan the week"]
  clear_my_inbox -->|continue| household_budget
  clear_my_inbox -->|revise| clear_my_inbox
  clear_my_inbox -->|skip the next one| cancel_unused_subscriptions
  household_budget -->|continue| cancel_unused_subscriptions
  household_budget -->|revise| household_budget
  household_budget -->|skip the next one| plan_my_week
  cancel_unused_subscriptions -->|continue| plan_my_week
  cancel_unused_subscriptions -->|revise| cancel_unused_subscriptions
  cancel_unused_subscriptions -->|skip the next one| END_
  plan_my_week -->|done| END_
  plan_my_week -->|revise| plan_my_week
  END_(["Done"])
```
