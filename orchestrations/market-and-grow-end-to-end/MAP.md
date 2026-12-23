# Map: Market and grow, end to end

```mermaid
flowchart TD
  seo_site_audit["Audit the site"]
  seo_article_from_keyword["Write one article"]
  repurpose_one_into_ten["Reuse it"]
  content_week["Plan a week"]
  lead_magnet_and_signup_page["Collect sign-ups"]
  seo_site_audit -->|continue| seo_article_from_keyword
  seo_site_audit -->|revise| seo_site_audit
  seo_site_audit -->|skip the next one| repurpose_one_into_ten
  seo_article_from_keyword -->|continue| repurpose_one_into_ten
  seo_article_from_keyword -->|revise| seo_article_from_keyword
  seo_article_from_keyword -->|skip the next one| content_week
  repurpose_one_into_ten -->|continue| content_week
  repurpose_one_into_ten -->|revise| repurpose_one_into_ten
  repurpose_one_into_ten -->|skip the next one| lead_magnet_and_signup_page
  content_week -->|continue| lead_magnet_and_signup_page
  content_week -->|revise| content_week
  content_week -->|skip the next one| END_
  lead_magnet_and_signup_page -->|done| END_
  lead_magnet_and_signup_page -->|revise| lead_magnet_and_signup_page
  END_(["Done"])
```
