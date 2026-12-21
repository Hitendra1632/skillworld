# Turn a talk or video into a blog post and posts

From a recorded talk or video, get a clean transcript, a blog post outline and draft, a short summary and social posts, using only what was said.

**For:** creator · **Time:** 30 min · **Needs:** nothing (only if you give an audio or video file instead of text: code execution and an OpenAI key; otherwise paste the text)

## Steps

1. **transcribe** (davila7): Get a clean, readable transcript of what was said.
2. **seo-content-brief** (AgriciDaniel): Plan the blog post: a working title, 4 to 6 headings and a short search-result blurb.
3. **copywriting** (coreyhaines31): Write the blog post draft from the outline, in the speaker's own words and ideas.
4. **social** (coreyhaines31): Write a three-sentence summary and three short social posts from the draft.
5. **copy-editing** (coreyhaines31): Check every claim and quote against the transcript and fix small wording slips.

## Done when

Every check must hold before the job counts as done:

- `all-files-exist`: All five output files exist and are non-empty: clean-transcript.md, blog-outline.md, blog-draft.md, summary-and-posts.md, blog-post-final.md. Check it by: Run ls -l on the output folder (or test -s for each name) and confirm every file has size above 0.
- `outline-simulated-and-headings`: blog-outline.md starts with the line 'SIMULATED, no web data' and has 4 to 6 headings for the post. Check it by: Run head -n 3 blog-outline.md and grep -c '^## ' blog-outline.md; the first lines contain SIMULATED and the count is between 4 and 6.
- `draft-headings-match-outline`: blog-draft.md has 4 to 6 headings and contains no greeting or speech-opener lines such as 'Hello' or 'Hi everyone'. Check it by: Run grep -c '^## ' blog-draft.md (expect 4 to 6) and grep -n -i -E '^(hello|hi everyone|hey everyone|welcome)' blog-draft.md (expect no output).
- `summary-and-three-posts`: summary-and-posts.md holds one summary of exactly 3 sentences and exactly 3 short posts. Check it by: Open summary-and-posts.md, count the sentences in the summary section and the number of post sections; both counts must equal 3.
- `numbers-match-transcript`: Every number, year and count in blog-post-final.md and summary-and-posts.md also appears in clean-transcript.md or in the user's inputs. Check it by: Run grep -o -E '[0-9][0-9,.]*' on blog-post-final.md and summary-and-posts.md; for each value grep for it in clean-transcript.md and the user's inputs; every value must be found.
- `quotes-are-spoken`: Every text inside quote marks in blog-post-final.md appears word for word in clean-transcript.md. Check it by: Extract each quoted string with grep -o '"[^"]*"' blog-post-final.md and grep -F each one (without the marks) in clean-transcript.md; none may be missing.
- `no-unmarked-gaps`: No placeholder or unverified claim is left untagged: every missing item is written [ADD: ...] or [to confirm: ...], and no bare TODO, TBD or 'lorem' text remains in the final files. Check it by: Run grep -n -i -E 'TODO|TBD|lorem|XXX' on blog-post-final.md and summary-and-posts.md (expect no output) and list all [ADD and [to confirm tags to confirm each has text after the colon.
- `final-has-notes-section`: blog-post-final.md contains the title, blurb, post, summary and posts first, then a 'Notes for you, delete before publishing' section with a Verdict and ends with one 'Next:' line. Check it by: Run grep -n -E 'Notes for you, delete before publishing|Verdict|^Next:' blog-post-final.md; all three appear, the Notes heading comes after the post body, and Next: is the last non-empty line.

## Try it

> Run the video-to-written-content autopilot. My talk or video is about: <topic>. I will paste the transcript when asked.
