# Map: Turn one idea into a month of content

```mermaid
flowchart TD
  idea_to_short_video["Make a short video"]
  repurpose_one_into_ten["Turn it into ten posts"]
  content_week["Write one week"]
  weekly_newsletter["Every week: the newsletter (repeats weekly)"]
  idea_to_short_video -->|continue| repurpose_one_into_ten
  idea_to_short_video -->|revise| idea_to_short_video
  idea_to_short_video -->|skip the next one| content_week
  repurpose_one_into_ten -->|continue| content_week
  repurpose_one_into_ten -->|revise| repurpose_one_into_ten
  repurpose_one_into_ten -->|skip the next one| weekly_newsletter
  content_week -->|another week| content_week
  content_week -->|revise| content_week
  content_week -->|newsletter| weekly_newsletter
  weekly_newsletter --> END_
  weekly_newsletter -.->|weekly| weekly_newsletter
  END_(["Done"])
```
