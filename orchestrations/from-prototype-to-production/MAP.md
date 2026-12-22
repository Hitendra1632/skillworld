# Map: From prototype to production

```mermaid
flowchart TD
  feature["Finish the feature"]
  deploy["Put it online"]
  secure["Check security"]
  mobile["Release the mobile app"]
  feature -->|go| deploy
  feature -->|fix| feature
  feature -->|stop| END_
  deploy -->|go| secure
  deploy -->|fix| deploy
  deploy -->|stop| END_
  secure -->|yes| mobile
  secure -->|no| END_
  secure -->|fix| secure
  mobile --> END_
  END_(["Done"])
```
