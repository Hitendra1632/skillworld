# Map: Freelance launch

```mermaid
flowchart TD
  profile["Profile and case studies"]
  brand["Brand basics"]
  portfolio_site["Portfolio site"]
  prices_and_terms["Prices and contract basics"]
  win_clients["Every week: win a client (repeats weekly)"]
  profile --> brand
  brand --> portfolio_site
  portfolio_site -->|happy| prices_and_terms
  portfolio_site -->|change| portfolio_site
  prices_and_terms --> win_clients
  win_clients --> END_
  win_clients -.->|weekly| win_clients
  END_(["Done"])
```
