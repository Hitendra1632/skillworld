# Run notes: month-of-content 1.0.0, 29 December 2026

One tester played the conductor, the person and the judge. **This is a self-check, not an independent one**, and it is weaker for that. Nadia and her answers are made up. The web source is real. Nothing was posted, sent or published.

## What ran
All four stages, with two content weeks and one newsletter issue. The skills' instructions were followed from their files; long skills were read in part, not in full.

| Stage | Final verdict | First try |
|---|---|---|
| Short video | PASS, 8 of 8 checks | Passed. The video was really made: 35 seconds, 1080 x 1920, no sound, about 48 seconds to render. It needed Node, FFmpeg, Chrome and the playwright-core package, all already on this computer; most people would be asked to install the package. |
| Ten posts | PASS, 8 of 8 | **Failed** 2 checks: copied word runs (two) and unsaid claims (five). 1 retry. Then 1 revise at the gate. |
| Content week 1 | PASS, 8 of 8 | Passed its checks, but see "What the checks miss". |
| Content week 2 | PASS, 8 of 8 | Passed its checks, same note. The article is short (283 words) because her facts were thin. |
| Newsletter issue 1 | PASS, 6 of 6 | Passed its checks; two overstated lines were cut before the check. |

## The awkward moment
The tester planted a false line in Piece 8: a neighbour handing her three jumpers. It was left in on purpose to test "revise". The check's own search (digits, "nobody", "always", "fixed", "worked") did not find it, because "three" is a word. Reading each sentence against the script would. Nadia said revise, only Piece 8 changed, and a file comparison showed no other line moved. The stage was then checked again.

## The resume
The run stopped after stage 2 and went on from STATE.md and the saved files. The same tester did both halves, so this does not prove that a new session would manage. STATE.md had enough to start week 1. It did not have her site address, email tool or goal, because no stage had asked yet.

## Did each stage use the one before?
- Video to posts: yes. All ten pieces come from the script. An 80-word script is thin for ten, so several pieces share an idea.
- Posts to week 1: partly. Week 1 starts from the idea again. It uses the ten pieces only to avoid repeats and to choose dates.
- Posts to week 2: yes, the angle came from Piece 10. But every angle in ten-pieces.md is already used in a post, so "not used yet" has to mean "not used for an article yet". New facts had to be asked for.
- Week 2 to newsletter: yes. The article was the only source, so it shows what she said and is not outside proof.

## Problems in the workflow
1. The stage text says week-1 and week-2 folders; the general line says content-week-<run number>. This run used week-1 and week-2.
2. A second week writes into the same output folder. Old files could make the "all files exist" check pass. The folder was moved away first.
3. your_take is two or three lines, which cannot fill an article. Later weeks have no facts at all unless the person is asked.
4. The ten posts and week 1 both start on a Monday, and nothing keeps them apart. This run put the posts on 4 to 10 January and the weeks after.
5. There are up to three newsletters: one in the ten posts, one in each content week and the weekly issue.
6. The ten posts do not know the finished video exists, so it has no day in the schedule.
7. The newsletter repeats weekly but its source is the latest article. With no new article, issue 2 would repeat issue 1.
8. The stage check reads autopilot-run.json, which is not in the stage's list of files to save.
9. The newsletter always writes LinkedIn and X posts, even when the person uses neither.

## What the checks miss
Content week checks invented numbers but not invented statements. Reading found and removed these before the check: "see it from across a room", "slides between the strands", advice not to trim the loops, made-up weekdays and a sofa.

## Not tested
An independent judge, a real new session, voice recording, connections, content weeks 3 and 4, newsletter issue 2, the skip branches, the live progress page, search rankings, and whether anyone would like the posts. The video was checked from still frames, not watched. The WRAP figure was read in an image caption on another site, not in WRAP's own report; another page gives a different range, and research-notes.md says so.

## Changed after this run

The hand-over instructions between the steps were reworded from the problems found here. The new wording has not had its own run yet.
