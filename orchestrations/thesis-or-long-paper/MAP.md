# Map: Thesis or long paper

```mermaid
flowchart TD
  question["Question and scope"]
  sources["Sources"]
  outline["Outline"]
  chapter["Write one chapter"]
  polish["Polish and citations"]
  defence["Slides and defence prep"]
  question -->|yes| sources
  question -->|no| question
  sources -->|yes| outline
  sources -->|more| sources
  outline -->|approve| chapter
  outline -->|revise| outline
  chapter -->|another| chapter
  chapter -->|done| polish
  polish --> defence
  defence --> END_
  END_(["Done"])
```
