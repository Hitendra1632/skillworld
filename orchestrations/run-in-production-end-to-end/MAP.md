# Map: Run in production, end to end

```mermaid
flowchart TD
  deploy_my_app["Deploy safely"]
  security_compliance_starter["Security gaps"]
  make_slow_queries_fast["Speed up queries"]
  cut_my_cloud_bill["Cut the bill"]
  deploy_my_app -->|continue| security_compliance_starter
  deploy_my_app -->|revise| deploy_my_app
  deploy_my_app -->|skip the next one| make_slow_queries_fast
  security_compliance_starter -->|continue| make_slow_queries_fast
  security_compliance_starter -->|revise| security_compliance_starter
  security_compliance_starter -->|skip the next one| cut_my_cloud_bill
  make_slow_queries_fast -->|continue| cut_my_cloud_bill
  make_slow_queries_fast -->|revise| make_slow_queries_fast
  make_slow_queries_fast -->|skip the next one| END_
  cut_my_cloud_bill -->|done| END_
  cut_my_cloud_bill -->|revise| cut_my_cloud_bill
  END_(["Done"])
```
