# Map: Build an AI app

```mermaid
flowchart TD
  chatbot_over_my_docs["Answer from documents"]
  build_an_ai_agent["Do one task"]
  test_my_ai_app["Test it"]
  guard_my_ai_agent["Protect it"]
  deploy_my_app["Put it online"]
  cut_my_ai_bill["Cut the bill"]
  chatbot_over_my_docs -->|continue| build_an_ai_agent
  chatbot_over_my_docs -->|revise| chatbot_over_my_docs
  chatbot_over_my_docs -->|skip the next one| test_my_ai_app
  build_an_ai_agent -->|continue| test_my_ai_app
  build_an_ai_agent -->|revise| build_an_ai_agent
  build_an_ai_agent -->|skip the next one| guard_my_ai_agent
  test_my_ai_app -->|continue| guard_my_ai_agent
  test_my_ai_app -->|fix the app| build_an_ai_agent
  test_my_ai_app -->|revise| test_my_ai_app
  test_my_ai_app -->|skip the next one| deploy_my_app
  guard_my_ai_agent -->|continue| deploy_my_app
  guard_my_ai_agent -->|revise| guard_my_ai_agent
  guard_my_ai_agent -->|skip the next one| cut_my_ai_bill
  deploy_my_app -->|continue| cut_my_ai_bill
  deploy_my_app -->|revise| deploy_my_app
  deploy_my_app -->|skip the next one| END_
  cut_my_ai_bill -->|done| END_
  cut_my_ai_bill -->|revise| cut_my_ai_bill
  END_(["Done"])
```
