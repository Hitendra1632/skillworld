# Podcast episode kit

From an episode transcript, get title options, show notes with chapters, clip picks with captions, and a cover-art brief.

**For:** creator · **Time:** 35 min · **Needs:** nothing

## Steps

1. **copywriting** (coreyhaines31): Write five title options, a short episode description, chapters with timestamps and key takeaways.
2. **social** (coreyhaines31): Pick the best five moments to clip, with timestamps and a caption for each, plus one text post.
3. **image** (coreyhaines31): Write a brief for the episode cover picture.
4. **copy-editing** (coreyhaines31): Check every timestamp, quote and claim in the show notes, clips and cover brief against the transcript, with only small wording fixes.

## Works better connected (optional)

- **Google Drive**: Picks up the transcript and past show notes. Without it: Asks you to paste the transcript.
- **Podcast host export**: Uses past episode titles and results. Without it: Uses the show info you give.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: show-notes.md, clips-and-posts.md, cover-art-brief.md, show-notes-final.md, transcript.txt and inputs.txt all exist and are not empty. Check it by: ls -l and wc -c on each of the six files; every size is above 0.
- `five-titles`: show-notes-final.md lists exactly five title options. Check it by: Open show-notes-final.md and count the entries in the title options list; the count is 5.
- `chapter-times-in-transcript`: Every chapter start in show-notes-final.md is a time written in transcript.txt or inputs.txt, or, only where neither gives a time for that moment, is [to confirm] followed by quoted opening words found in transcript.txt. Check it by: grep each chapter time in transcript.txt and inputs.txt; for each [to confirm] start, grep its opening words in transcript.txt and check neither file gives a time for them.
- `five-clips-no-end-times`: clips-and-posts.md lists exactly five clips (or fewer, with a line saying the transcript does not hold five distinct moments), each with a length marked [to confirm], no end time, and a start that is a time written in transcript.txt or inputs.txt or, only where neither gives one, [to confirm] followed by quoted opening words. Check it by: Count the clips; grep each start time in transcript.txt and inputs.txt (for [to confirm] starts, grep the opening words and check no time is given for them); check each length and that no end time appears.
- `quotes-verbatim`: Every phrase inside quote marks in clips-and-posts.md and show-notes-final.md appears word for word in transcript.txt. Check it by: Extract each quoted phrase from the two files and grep for it in transcript.txt; every phrase is found.
- `post-count-matches`: Any number in the LinkedIn or X post in clips-and-posts.md (such as 'three changes') equals the number of items actually listed for it. Check it by: Read the post in clips-and-posts.md, recount the items it refers to, and compare with the number stated.
- `no-invented-details`: The mood, colour, picture ideas and on-image text in cover-art-brief.md name no time of day, season, place or object absent from inputs.txt and transcript.txt, and the 3000x3000 size is marked as general guidance or [to confirm]. Check it by: Read only those four parts (skip the 'what to avoid' list and general size or readability guidance), look up each time, season, place and object word in transcript.txt and inputs.txt, and grep for 3000x3000 to check its label.
- `placeholders-once`: Each [ADD: ...] placeholder appears once, in the header block of show-notes-final.md, and no '(draft)' label remains. Check it by: grep -c '\[ADD:' and grep -n '(draft)' show-notes-final.md; each placeholder text occurs once and there are no draft labels.

## Try it

> Run the podcast-episode-kit autopilot. My show: <name and who it is for>. I will paste the episode transcript when asked.
