# Map: From product to repeat orders

```mermaid
flowchart TD
  product_listing_pack["List the product"]
  ad_creative_set["Write the ads"]
  audit_my_ads["Check the ads (repeats monthly)"]
  customer_support_desk["Answer customers (repeats daily)"]
  orders_and_returns_desk["Handle orders and returns (repeats daily)"]
  reviews_to_fixes["Fix what comes back"]
  weekly_business_report["Read the week (repeats weekly)"]
  product_listing_pack -->|continue| ad_creative_set
  product_listing_pack -->|revise| product_listing_pack
  product_listing_pack -->|skip the next one| audit_my_ads
  ad_creative_set -->|continue| audit_my_ads
  ad_creative_set -->|revise| ad_creative_set
  ad_creative_set -->|skip the next one| customer_support_desk
  audit_my_ads -->|continue| customer_support_desk
  audit_my_ads -->|revise| audit_my_ads
  audit_my_ads -->|skip the next one| orders_and_returns_desk
  audit_my_ads -.->|monthly| audit_my_ads
  customer_support_desk -->|continue| orders_and_returns_desk
  customer_support_desk -->|revise| customer_support_desk
  customer_support_desk -->|skip the next one| reviews_to_fixes
  customer_support_desk -.->|daily| customer_support_desk
  orders_and_returns_desk -->|continue| reviews_to_fixes
  orders_and_returns_desk -->|revise| orders_and_returns_desk
  orders_and_returns_desk -->|skip the next one| weekly_business_report
  orders_and_returns_desk -.->|daily| orders_and_returns_desk
  reviews_to_fixes -->|continue| weekly_business_report
  reviews_to_fixes -->|revise| reviews_to_fixes
  reviews_to_fixes -->|skip the next one| END_
  weekly_business_report -->|done| END_
  weekly_business_report -->|revise| weekly_business_report
  weekly_business_report -.->|weekly| weekly_business_report
  END_(["Done"])
```
