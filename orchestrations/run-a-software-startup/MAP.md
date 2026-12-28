# Map: From an idea to paying users

```mermaid
flowchart TD
  validate_an_idea["Check the idea"]
  prd_from_rough_idea["Decide what to build"]
  ship_a_feature["Build the first version"]
  pre_launch_security_check["Check it is safe"]
  deploy_my_app["Put it online"]
  launch_a_product["Launch it"]
  fix_signup_to_first_use["Keep new users"]
  customer_support_desk["Answer customers (repeats daily)"]
  investor_update["Update investors (repeats monthly)"]
  validate_an_idea -->|continue| prd_from_rough_idea
  validate_an_idea -->|revise| validate_an_idea
  validate_an_idea -->|skip the next one| ship_a_feature
  prd_from_rough_idea -->|continue| ship_a_feature
  prd_from_rough_idea -->|revise| prd_from_rough_idea
  prd_from_rough_idea -->|skip the next one| pre_launch_security_check
  ship_a_feature -->|continue| pre_launch_security_check
  ship_a_feature -->|revise| ship_a_feature
  ship_a_feature -->|skip the next one| deploy_my_app
  pre_launch_security_check -->|continue| deploy_my_app
  pre_launch_security_check -->|revise| pre_launch_security_check
  pre_launch_security_check -->|skip the next one| launch_a_product
  deploy_my_app -->|continue| launch_a_product
  deploy_my_app -->|revise| deploy_my_app
  deploy_my_app -->|skip the next one| fix_signup_to_first_use
  launch_a_product -->|continue| fix_signup_to_first_use
  launch_a_product -->|revise| launch_a_product
  launch_a_product -->|skip the next one| customer_support_desk
  fix_signup_to_first_use -->|continue| customer_support_desk
  fix_signup_to_first_use -->|revise| fix_signup_to_first_use
  fix_signup_to_first_use -->|skip the next one| investor_update
  customer_support_desk -->|continue| investor_update
  customer_support_desk -->|revise| customer_support_desk
  customer_support_desk -->|skip the next one| END_
  customer_support_desk -.->|daily| customer_support_desk
  investor_update -->|done| END_
  investor_update -->|revise| investor_update
  investor_update -.->|monthly| investor_update
  END_(["Done"])
```
