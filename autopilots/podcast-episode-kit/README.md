# Podcast episode kit

From an episode transcript, get title options, show notes with chapters, clip picks with captions, and a cover-art brief.

**For:** creator · **Time:** 35 min · **Needs:** nothing

## Steps

1. **copywriting** (coreyhaines31): Write five title options, a short episode description, chapters with timestamps and key takeaways.
2. **social** (coreyhaines31): Pick the best five moments to clip, with timestamps and a caption for each, plus one text post.
3. **image** (coreyhaines31): Write a brief for the episode cover picture.
4. **copy-editing** (coreyhaines31): Check every timestamp, quote and claim in the show notes, clips and cover brief against the transcript, with only small wording fixes.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: The four output files show-notes.md, clips-and-posts.md, cover-art-brief.md and show-notes-final.md all exist and are not empty. Check it by: ls -l and wc -c on each file; every size is above 0.
- `five-titles`: show-notes.md lists exactly five title options. Check it by: Open show-notes.md and count the entries in the title options list; the count is 5.
- `chapter-times-in-transcript`: Every chapter timestamp in show-notes-final.md appears as a [mm:ss] time in the user's transcript. Check it by: grep each chapter time in the transcript input; every time has a match.
- `five-clips-no-end-times`: clips-and-posts.md lists exactly five clips, each with a start time from the transcript, and no clip has an invented end time (length is marked [to confirm]). Check it by: Count clip entries; grep each start time in the transcript; confirm each length reads [to confirm] and no end time appears.
- `quotes-verbatim`: Every phrase inside quote marks in the clip captions and show notes appears word for word in the transcript. Check it by: Extract each quoted phrase with grep and search for it in the transcript text; every phrase is found.
- `post-count-matches`: Any number in the LinkedIn or X post (such as 'three changes') equals the number of items actually listed for it. Check it by: Read the post, recount the items it refers to in the same file, and compare to the number stated.
- `no-invented-details`: cover-art-brief.md contains no time of day, season, place or object that is absent from show_info and the transcript, and its 3000x3000 size is marked as general guidance or [to confirm]. Check it by: grep cover-art-brief.md for time, season, place and object words and look each up in the transcript and show_info; grep for 3000x3000 and check the label beside it.
- `placeholders-once`: Each [ADD: ...] placeholder appears once, in the header block of show-notes-final.md, and no '(draft)' label remains. Check it by: grep -c '\[ADD:' and grep -n '(draft)' show-notes-final.md; each placeholder text occurs once and there are no draft labels.

## Try it

> Run the podcast-episode-kit autopilot. My show: <name and who it is for>. I will paste the episode transcript when asked.
