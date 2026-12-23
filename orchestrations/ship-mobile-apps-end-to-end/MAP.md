# Map: Ship mobile apps, end to end

```mermaid
flowchart TD
  mobile_app_health_check["Check the app"]
  ship_a_mobile_release["Prepare the release"]
  app_store_launch_kit["Store launch kit"]
  mobile_app_health_check -->|continue| ship_a_mobile_release
  mobile_app_health_check -->|revise| mobile_app_health_check
  mobile_app_health_check -->|skip the next one| app_store_launch_kit
  ship_a_mobile_release -->|continue| app_store_launch_kit
  ship_a_mobile_release -->|revise| ship_a_mobile_release
  ship_a_mobile_release -->|skip the next one| END_
  app_store_launch_kit -->|done| END_
  app_store_launch_kit -->|revise| app_store_launch_kit
  END_(["Done"])
```
