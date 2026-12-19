# ADR 0001: JSON file storage
Status: accepted. Context: single user, offline, no deps. Decision: one JSON file, rewritten on every add. Alternatives: sqlite3 (heavier than needed), CSV (no types). Consequence: not safe for concurrent writers; fine for one person. Revisit if > ~10k items.
(No existing ADR convention found in project, so the skill's default layout was used.)
