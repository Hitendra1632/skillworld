# Map: Idea to shipped app

```mermaid
flowchart TD
  spec["Spec"]
  architecture["Architecture"]
  slice["Build one slice"]
  docs["Docs"]
  release["Release plan"]
  post_release["Post-release fixes"]
  spec -->|approve| architecture
  spec -->|revise| spec
  architecture -->|approve| slice
  architecture -->|revise| architecture
  slice -->|another| slice
  slice -->|done| docs
  docs --> release
  release -->|released| post_release
  release -->|wait| release
  post_release --> END_
  END_(["Done"])
```
