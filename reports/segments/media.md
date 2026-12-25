# Segment: Media and video (scripts, captions, thumbnails, edits)

Assessed 2026-12-25. **Weighted total: 3.50 / 5.** Real demand and many video-editing skills, but weak on the parts creators ask for by name (thumbnails, captions, scripts), crowded by funded products, and no evidence yet that a great result arrives in 5 minutes.

## 1. What the catalogue has

Membership: final set means `status: winner` in `data/skills.json` (346 skills). I took the whole `media` vertical (20), then judged by name and description which serve the four jobs. Scores measure adoption, freshness and structure, **not** results from running the skill (`METHODOLOGY.md`, "Known limits").

**Core to video, audio, captions or edits (16):**

| Skill | Score | Skill | Score |
|---|--:|---|--:|
| video | 93.8 | repo-launch-video | 80.0 |
| video-editing | 86.4 | video-shotcraft | 78.4 |
| videodb | 86.4 | video-use | 77.9 |
| sora | 84.0 | ffmpeg-skill | 76.0 |
| manim-video | 83.9 | autoclip | 73.9 |
| brag | 83.1 | rea-video | 82.5 |
| transcribe | 82.0 | tasteforge-video | 81.4 |
| remotion-motion-graphics | 81.2 | javascript-animation | 81.0 |

**Other media-vertical skills (4):** slack-gif-creator 97.7, luma-imagegen 84.0, imagegen 84.0, baoyu-image-gen 80.7.

**Borrowed from other verticals:** copywriting, social, content-strategy, copy-editing (93.8 each), image (92.8), banner-design (89.8).

**Gaps.** No final-set skill has thumbnail, caption, subtitle, YouTube or script-writing in its name. The nearest ones missed the set: baoyu-youtube-transcript 86.7 and youtube-full 77.6 (cut by the vertical cap), youtube-editing 67.9 and youtube-clipper 58.8 (below the bar). The media vertical is at its cap of 20.

**Existing autopilots (10).** Autopilots carry no score of their own, so the scores are those of the skills in their steps. Membership: the job starts or ends in video or audio.

| Autopilot | Skills (score) | Stated time | Review date |
|---|---|---|---|
| idea-to-short-video | content-strategy, copywriting, video, social (93.8), javascript-animation (81.0) | 30 min + render | none |
| idea-to-explainer-video | same as above | 60 min + render | none |
| long-video-to-shorts | autoclip (73.9), ffmpeg-skill (76.0), social (93.8) | 30-60 min | 12-23 |
| edit-talking-head-video | video-use (77.9), ffmpeg-skill (76.0) | 30 min | 12-23 |
| launch-video | brag (83.1), ffmpeg-skill (76.0) | 60 min | 12-23 |
| product-demo-video | video-shotcraft (78.4), ffmpeg-skill (76.0) | 40 min | 12-23 |
| how-was-this-video-made | rea-video (82.5), ffmpeg-skill (76.0), copy-editing (93.8) | 20-40 min | 12-23 |
| ai-video-shot-plan | video, copywriting (93.8) | 25 min | 12-24 |
| video-to-written-content | transcribe (82.0), seo-content-brief (89.1), copywriting, social, copy-editing (93.8) | 30 min | 12-23 |
| podcast-episode-kit | copywriting, social, copy-editing (93.8), image (92.8) | 35 min | 12-23 |

Adjacent and not counted: repurpose-one-into-ten, content-week.

- Review dates come from `data/autopilots_reviewed.json`. A date is not proof of a real run on real footage.
- In the `examples/` folders, only podcast-episode-kit has output files, and its run used an invented transcript (`RUN-NOTES.md`). The long-video-to-shorts example says no clip was made.
- `data/autopilots_health.json` shows zero reported runs.
- In `data/usage.csv`, the video and podcast autopilot assets peak at 0 or 1 downloads. This says nothing either way about outside demand.

## 2. Demand evidence

### GitHub (read with `gh`, 2026-12-25)

| Repo | Stars | Created | Last push |
|---|--:|---|---|
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (standalone tool) | 150,815 | 2024-03 | 12-25 |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 113,700 | 2026-03 | 12-25 |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 91,008 | 2026-03 | 12-24 |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) (library) | 81,471 | 2020-06 | 12-25 |
| [browser-use/video-use](https://github.com/browser-use/video-use) | 32,755 | 2026-04 | 10-08 |
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 28,974 | 2026-07 | 12-24 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 25,040 | 2025-07 | 12-25 |
| [latent-spaces/brag](https://github.com/latent-spaces/brag) | 24,853 | 2026-06 | 12-21 |
| [rea-video](https://github.com/JuneYaooo/rea-video) | 21,799 | 2026-10 | 12-25 |
| [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 18,715 | 2026-09 | 12-25 |
| [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | 11,549 | 2026-09 | 09-16 |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 10,230 | 2026-01 | 12-21 |

Caption-only and thumbnail-only searches returned much smaller repos, for example [oil-cover](https://github.com/oil-oil/oil-cover) (361) and [oil-subtitle](https://github.com/oil-oil/oil-subtitle) (139). Stars show interest from people who use GitHub, not from creators at large.

### Product Hunt launches (points, from the Product Hunt connector)

- [Clueso MCP](https://www.producthunt.com/posts/clueso-mcp-2): 619, 2026-09-22
- [Cardboard](https://www.producthunt.com/posts/cardboard-4): 511, 2026-03-11
- [ChatCut](https://www.producthunt.com/posts/chatcut-2): 425, 2026-07-10
- [Thumbfa.st](https://www.producthunt.com/posts/thumbfa-st): 413, 2026-01-25
- [Thumbmagic](https://www.producthunt.com/posts/thumbmagic-5): 310, 2026-06-23
- [Clueso AI](https://www.producthunt.com/posts/clueso-ai): 304, 2026-12-17
- [OpusClip 4.0](https://www.producthunt.com/posts/opusclip-4-0): 149, 2026-11-04

This shows demand and also competition. Several of these already work from inside Claude or through MCP.

### Hacker News (through the Algolia search API)

- [Palmier Pro, a video editor built for AI](https://news.ycombinator.com/item?id=49022911): 191 points, 2026-07
- [Kino AI video editor](https://news.ycombinator.com/item?id=50368804): 112 points, 2026-11

### Reddit r/ClaudeAI

**Not verified.** Reddit refused the search tool and served a page without results to a direct request. I have no thread links or upvote counts.

### X

**Engagement not verified.** X returned HTTP 402 on direct fetch, so no likes were read. These links come from web search results:

- [Video Use announcement](https://x.com/gregpr07/status/2044554557221675380) (the search summary reported about 272.7K views; I could not confirm it)
- [A Claude Code video editing skill](https://x.com/ayushunleashed/status/2029747545132486985)
- [An open-sourced local editing skill](https://x.com/makevoid/status/2115484502566862915)

## 3. Hero autopilot (draft): "Publish pack from your recording"

**Job.** You have recorded a video. Get everything needed to publish it, using only what you said.

**Inputs.** A timed transcript (.srt from YouTube Studio, or pasted with timestamps). Optional: channel audience, one past title you liked.

**Connectors.** None required. Google Drive is optional for picking up the file.

**Steps.**

| # | Step | Skill (score) | Output |
|---|---|---|---|
| 1 | Clean the captions, keep timings | transcribe (82.0), used for cleanup only | captions.srt |
| 2 | Hook, 5 titles, description, chapters | copywriting (93.8) | publish.md |
| 3 | Pick 3 short clips with start, end, spoken hook | video (93.8) | clips.md |
| 4 | Three thumbnail concepts as a self-contained HTML page, 1280x720 | image (92.8) or banner-design (89.8) | thumbnails.html |
| 5 | Posts for each clip | social (93.8) | posts.md |
| 6 | Check every claim, quote and timestamp | copy-editing (93.8) | final report |

Optional seventh step when FFmpeg and the video file are present: cut the three clips with ffmpeg-skill (76.0).

**Done means** (mechanical where possible):

- captions.srt parses, cues do not overlap, and it ends within 2 seconds of the source.
- Chapters start at 00:00 and every timestamp exists in the transcript.
- Each title is 100 characters or fewer.
- There are exactly 3 clips, each 20-60 seconds, and each hook is word for word in the transcript.
- thumbnails.html has 3 frames at 1280x720, loads nothing from the internet, and has 5 words or fewer on each.
- Every number and quote in the posts appears in the transcript.

**Not yet proven.** No run of this draft exists. The 5-minute target is a design goal. The thumbnail step is the riskiest: the image skill assumes API keys (noted in the podcast-episode-kit run notes), and HTML mock-ups may look plain.

It overlaps heavily with podcast-episode-kit and video-to-written-content. It would be better as a merge of those than as an eleventh media autopilot.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Very high stars on video repos and several 300-600 point launches. Not 5: Reddit and X engagement are unverified, and much of the interest goes to funded or standalone tools. |
| Skill depth | 20% | 3 | 16 core skills and strong writing skills. No thumbnail, caption or script-writing specialist; the real cutting tools score 73.9-77.9; none is scored by running it. |
| Judgeable "done" | 15% | 4 | Timings, lengths, counts, quotes and file formats can be checked. Whether a hook or thumbnail is good cannot be checked objectively. |
| Time to wow | 15% | 3 | A text pack with no setup could plausibly arrive in 5 minutes, unmeasured. Every existing media autopilot states 20-60 minutes. |
| Shareability | 15% | 3 | Clips and thumbnails are shareable, but this hero's zero-setup output is mostly text and mock-ups. |
| Low setup | 10% | 4 | The hero needs no connector. Actual video output needs FFmpeg, and some paths need Node, Python or an ElevenLabs or OpenAI key. |

**Total:** 0.25x4 + 0.20x3 + 0.15x4 + 0.15x3 + 0.15x3 + 0.10x4 = **3.50**

## Main weaknesses

1. The impressive result (an edited video) and the easy setup do not come together. Zero setup gives text.
2. Funded products already serve this job with a hosted editor, which a skill pack lacks.
3. Ten media autopilots exist with no recorded user runs. Proving one or two on real footage matters more than adding another.
4. The autopilots that edit or cut existing footage (edit-talking-head-video, long-video-to-shorts) are tagged for the `developer` audience, not `creator`.

## To verify before choosing this segment

- Time three real runs of the draft with a stranger's .srt file.
- Run edit-talking-head-video and long-video-to-shorts end to end on real footage.
- Read Reddit and X engagement by hand.
