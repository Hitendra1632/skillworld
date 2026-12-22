# Turn a talk or video into a blog post and posts

From a recorded talk or video, get a clean transcript, a blog post outline and draft, a short summary and social posts, using only what was said.

**For:** creator · **Time:** 30 min · **Needs:** nothing (only if you give an audio or video file instead of text: code execution and an OpenAI key; otherwise paste the text)

## Steps

1. **transcribe** (davila7): Get a clean, readable transcript of what was said.
2. **seo-content-brief** (AgriciDaniel): Plan the blog post: a working title, 4 to 6 headings (fewer if very short) and a short search-result blurb.
3. **copywriting** (coreyhaines31): Write the blog post draft from the outline, in the speaker's own words and ideas.
4. **social** (coreyhaines31): Write a three-sentence summary and three short social posts from the draft.
5. **copy-editing** (coreyhaines31): Check every claim and quote against the transcript and fix small wording slips.

## Works better connected (optional)

- **YouTube captions**: Uses your existing captions. Without it: Asks you to paste the transcript.
- **Google Drive**: Picks up the transcript from your folder. Without it: Asks you to paste the transcript.

## Done when

Every check must hold before the job counts as done:

- `all-files-exist`: All five output files exist and are non-empty: clean-transcript.md, blog-outline.md, blog-draft.md, summary-and-posts.md, blog-post-final.md. Check it by: Run ls -l on the output folder (or test -s for each name) and confirm every file has size above 0.
- `outline-simulated-and-headings`: blog-outline.md starts with the line 'SIMULATED, no web data' and has 4 to 6 headings for the post (1 to 6 if the transcript in clean-transcript.md is under 250 words). Check it by: Run head -n 3 blog-outline.md and grep -c '^## ' blog-outline.md; the first lines contain SIMULATED and the count is 4 to 6. If wc -w clean-transcript.md (not counting file notes and timestamps) is under 250, a count of 1 to 6 passes.
- `draft-headings-match-outline`: blog-draft.md has the outline's headings, 4 to 6 of them (1 to 6 if the transcript is under 250 words), and no greeting or speech-opener lines such as 'Hello' or 'Hi everyone'. Check it by: Run grep '^## ' on blog-outline.md and blog-draft.md and compare; a difference passes only if the chat said why. The draft count is 4 to 6, or 1 to 6 when wc -w clean-transcript.md is under 250. Run grep -n -i -E '^(hello|hi everyone|hey everyone|welcome)' blog-draft.md (expect no output).
- `summary-and-three-posts`: summary-and-posts.md holds one summary of exactly 3 sentences and exactly 3 short posts. Check it by: Open summary-and-posts.md, count the sentences in the summary section and the number of post sections; both counts must equal 3.
- `numbers-match-transcript`: Every number, year and count stated as a fact in the title, blurb, post, summary and social posts also appears, in digits or words, in clean-transcript.md or in the user's inputs. Post labels, list numbering and the notes section do not count. Check it by: Run sed '/Notes for you, delete before publishing/,$d' blog-post-final.md | cat - summary-and-posts.md | sed -E 's/^([#*][^0-9]*)?[Pp]ost [0-9]+//; s/^ *[0-9]+[.)] //' | grep -o -E '[0-9][0-9,.]*' | sed -E 's/[.,]+$//' | sort -u. Ignore any remaining labels or notes; search for each other value, or the same number written as a word, in clean-transcript.md and the user's inputs; all must be found.
- `quotes-are-spoken`: Every text inside quote marks above 'Notes for you, delete before publishing' in blog-post-final.md appears word for word in clean-transcript.md. Check it by: Run sed '/Notes for you, delete before publishing/,$d' blog-post-final.md | grep -o '"[^"]*"' and grep -F each result (without the marks) in clean-transcript.md; none may be missing. Check curly-quoted text above the Notes heading the same way.
- `no-unmarked-gaps`: No placeholder or unverified claim is left untagged: every missing item is written [ADD: ...] or [to confirm: ...], and no bare TODO, TBD or 'lorem' text remains in the final files. Check it by: Run grep -n -i -E 'TODO|TBD|lorem|XXX' on blog-post-final.md and summary-and-posts.md (expect no output) and list all [ADD and [to confirm tags to confirm each has text after the colon.
- `final-has-notes-section`: blog-post-final.md contains the title, blurb, post, summary and posts first, then a 'Notes for you, delete before publishing' section with a Verdict and ends with one 'Next:' line. Check it by: Run grep -n -E 'Notes for you, delete before publishing|Verdict|^Next:' blog-post-final.md; all three appear, the Notes heading comes after the post body, and Next: is the last non-empty line.

## Try it

> Run the video-to-written-content autopilot. My talk or video is about: <topic>. I will paste the transcript when asked.
