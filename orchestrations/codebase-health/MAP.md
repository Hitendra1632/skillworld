# Map: Codebase health programme

```mermaid
flowchart TD
  map["Map and audit"]
  backlog["Risk-ranked backlog"]
  fix_batch["Fix one batch"]
  ci_and_docs["CI and docs"]
  monthly_report["Every month: health report (repeats monthly)"]
  map --> backlog
  backlog -->|approve| fix_batch
  backlog -->|revise| backlog
  fix_batch -->|another| fix_batch
  fix_batch -->|done| ci_and_docs
  ci_and_docs --> monthly_report
  monthly_report --> END_
  monthly_report -.->|monthly| monthly_report
  END_(["Done"])
```
