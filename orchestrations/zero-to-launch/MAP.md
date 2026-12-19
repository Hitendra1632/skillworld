# Map: Zero to launch

```mermaid
flowchart TD
  validate["Is it worth building?"]
  position["Say what it is"]
  brand["Look like a real company"]
  page_and_content["Landing page and launch content"]
  launch_day["Launch day checklist"]
  growth_loop["Every week: content and numbers (repeats weekly)"]
  validate -->|go| position
  validate -->|pivot| validate
  validate -->|stop| END_
  position --> brand
  brand --> page_and_content
  page_and_content --> launch_day
  launch_day -->|ready| growth_loop
  launch_day -->|adjust| page_and_content
  growth_loop --> END_
  growth_loop -.->|weekly| growth_loop
  END_(["Done"])
```
