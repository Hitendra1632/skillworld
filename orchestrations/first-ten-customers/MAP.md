# Map: First ten customers

```mermaid
flowchart TD
  buyer["Pick who to go after"]
  offer["Make the offer"]
  outreach_kit["Outreach kit"]
  discovery["Prepare discovery calls"]
  proposal["Proposal when a lead is ready"]
  pipeline_review["Every week: pipeline review (repeats weekly)"]
  buyer --> offer
  offer -->|happy| outreach_kit
  offer -->|rework| offer
  outreach_kit --> discovery
  discovery --> proposal
  proposal -->|another| proposal
  proposal -->|review| pipeline_review
  pipeline_review --> END_
  pipeline_review -.->|weekly| pipeline_review
  END_(["Done"])
```
