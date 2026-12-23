# Map: Build software, end to end

```mermaid
flowchart TD
  inherit_a_codebase["Map the code"]
  bug_to_fix_with_tests["Fix a bug"]
  ship_a_feature["Ship a feature"]
  pr_review_and_cleanup["Review the change"]
  api_docs_from_code["Document the API"]
  pre_launch_security_check["Check before launch"]
  inherit_a_codebase -->|continue| bug_to_fix_with_tests
  inherit_a_codebase -->|revise| inherit_a_codebase
  inherit_a_codebase -->|skip the next one| ship_a_feature
  bug_to_fix_with_tests -->|continue| ship_a_feature
  bug_to_fix_with_tests -->|revise| bug_to_fix_with_tests
  bug_to_fix_with_tests -->|skip the next one| pr_review_and_cleanup
  ship_a_feature -->|continue| pr_review_and_cleanup
  ship_a_feature -->|revise| ship_a_feature
  ship_a_feature -->|skip the next one| api_docs_from_code
  pr_review_and_cleanup -->|continue| api_docs_from_code
  pr_review_and_cleanup -->|revise| pr_review_and_cleanup
  pr_review_and_cleanup -->|skip the next one| pre_launch_security_check
  api_docs_from_code -->|continue| pre_launch_security_check
  api_docs_from_code -->|revise| api_docs_from_code
  api_docs_from_code -->|skip the next one| END_
  pre_launch_security_check -->|done| END_
  pre_launch_security_check -->|revise| pre_launch_security_check
  END_(["Done"])
```
