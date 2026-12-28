# Real runs: the one-file skill (master/SKILL.md)

The site says "Tested" only for a row with a date (YYYY-MM-DD) and `pass`. Fill a row only after a real run on that AI.

| AI | way | date | result | notes |
|---|---|---|---|---|
| claude-code | upload | 2026-12-28 | pass | job from GitHub, single skill from GitHub, offline ZIP, offline plain file, missing file, tampered inside copy, nothing fits |
| claude | upload |  |  |  |
| gemini | upload |  |  |  |
| chatgpt-work | upload |  |  |  |

## Picking the right job (2026-12-28, fast and standard levels)

100 Skill Scout requests plus 20 unclear or off-topic ones.

| level | expected job or skill | rightly declined | forced a job on an off-topic request |
|---|---|---|---|
| fast | 68 of 80 | 40 of 40 | 0 |
| standard | 67 of 80 | 40 of 40 | 0 |

Counting the 20 Scout requests that expect nothing, that is 88 and 87 of 100: under the aim of 90 of 99.
Most misses are a newer job doing the same work (privacy policy, NDA, translation, literature review) that the older expected answers do not list. The tests were not changed.
The last wording change (how to read the job file) does not touch the job list, so this was not run again after it.
