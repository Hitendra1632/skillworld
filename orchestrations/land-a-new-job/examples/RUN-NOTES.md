# Run notes: land-a-new-job

A real run of all four stages with a made-up person, on 29 December 2026. January 2027 dates are simulated. One AI session played the conductor, the person and the checker, so **every check here is a self-check**, which is weaker than the separate judge the workflow asks for. Outputs are concise versions.

**How closely the skills were followed:** each step followed the instructions written in its autopilot. Of the 19 skills behind them, 3 were read in full or nearly so (`job-search-brief`, `job-research`, `job-check`) and 5 in part (`linkedin-search-plan`, `job-description-analyzer`, `resume-tailor`, `offer-comparison-analyzer`, `idea-refine`). The others were not opened, although the run records list them as used. So this tests the workflow and the autopilots more than the single skills.

## Result
| Stage | First try | Final | Notes |
|---|---|---|---|
| 1. Find openings | pass, 6 of 6 | PASS | 8 openings, under the target of 10; the file says so |
| 2. Shape the application | pass, 7 of 7 | PASS | One overclaim found by reading, not by any check (below) |
| 3. Show one project | pass, 8 of 8 | PASS | 3 blanks left for the person |
| 4. Choose an offer | **fail**, 7 of 8 | PASS after 1 retry | `figures-match-inputs` failed (below) |

The two stage-level checks (files not empty, autopilot verdict PASS) passed for all four stages.

## What went wrong first
- **Stage 4:** the comparison turned travel into weekly hours using "2 trips" and "60 minutes". The check allows only numbers from the offers. The totals were removed and the marks now rest on the typed minutes and days. The winner and the scores did not change.
- **Stage 2:** the first letter said she already knew how to plan "weekly collections". Her facts only mention drop-offs. All seven checks passed with that sentence in place; it was removed after reading the letter again. The claims table had no row for it, and no check asks for a row for every sentence of the letter.

## The awkward moments
1. **Only a link instead of the post.** The conductor asked for the full text and said how to copy it. The stage goal is clear about this and it worked.
2. **Only one offer at first.** The stage goal says the stage waits for two offers. The offer autopilot can compare one offer with the current job. The person was given both choices and chose to wait.
3. **Dates that clash.** Tennant Row's start date (15 February) comes before the end of her notice (20 February). Stage 4 showed this.

## The resume
Stopped after stage 2. Stage 3 was started from `STATE.md` and the saved files: the resume lines, job title, picked opening and next question were all there. It was the same session re-reading the files, so it shows the files hold enough; it is not proof with a truly new session. It worked partly because this run saved things the workflow does not ask for: the full job post (`job-post.md`) and the job title inside `job-match.md`.

## Hand-overs
| From | To | Useful? |
|---|---|---|
| `goal`, `resume` | Stage 1 | Yes |
| checked-openings.md | Stage 2 | Yes: two "keep" rows to pick from |
| job-match.md | Stage 3, project | Yes: the "met" rows pointed at the packing line |
| job-match.md | Stage 3, job title | Only because this run added a title line. The autopilot does not ask for one |
| job-brief.md deal-breakers | Stage 4 | Yes as a pass or fail screen, but the offer autopilot expects savings, dependants and how long to stay, which had to be asked for |
| job-post.md | Stage 4 | A bonus: the post gave a daily start time that the offer left out |

Gaps in the workflow:
- Gate 2 has no choice for "another application", although the goal says to come back for each one.
- Gate 3 has no "wait for offers" choice.
- Nothing updates job-tracker.csv after she applies.
- The saved-file lists leave out claims-check.md, stress-test.md and autopilot-run.json, although the stage check needs the last one.

## Real and not real
- Real: two web searches for openings. Three leads were listed. None could be opened (refused, not found, or no answer), so all are "unverified".
- Made up: the person, five pasted job posts, both offers, all amounts and all answers.

## Not tested
- The skills that were not opened (see the top)
- Saving STATE.md while waiting for offers: it was saved after stage 2 and at the end only
- A separate judge, and a truly new session for the resume
- "Revise" and "skip" at the gates, and a second application run
- Comparing one offer with the current job
- Google Drive, GitHub and Gmail connections; the progress log; choosing models per step
- The memo in Word: the file was built by hand, unzips cleanly and its text was read with a Mac tool, but nobody looked at the page
- Whether any real employer would respond. Nothing was sent.

## Changed after this run

The hand-over instructions between the steps were reworded from the problems found here. The new wording has not had its own run yet.
