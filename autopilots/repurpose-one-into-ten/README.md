# Turn one piece into ten

Take one article, video script or newsletter you already made and get ten ready-to-post pieces for different platforms, with picture briefs.

**For:** creator · **Time:** 40 min · **Needs:** nothing

## Steps

1. **social** (coreyhaines31): Pick the best parts of your piece and write up to eight short pieces for the places you named: text posts and a numbered series of short messages, plus, only if you post there, a swipe-through post (a carousel), short video scripts and a one-sentence quote picture. Newsletter only: at most two short notes (your newsletter piece is written in the next step).
2. **copywriting** (coreyhaines31): Write the last two pieces. With a newsletter: a section (or a short pointer to an issue already sent) and three subject lines, or three headings if it goes inside your usual issue. No newsletter named: two more posts for the places you named. Add an unnumbered two-sentence blurb only if you named a profile, bio or social account.
3. **image** (coreyhaines31): Write short briefs for the pictures that go with the posts, only where you have a place to use them.
4. **copy-editing** (coreyhaines31): Tighten the pieces in your voice, put them in one file in posting order with a schedule, and tell you the first thing to send and when.

## Works better connected (optional)

- **Google Drive**: Picks up your source piece and voice samples. Without it: Asks you to paste the piece.
- **Social scheduler**: Saves the posts as drafts in your scheduler. Without it: Saves the posts as text files you can copy.
- **Email tool export**: Uses what your readers opened before. Without it: Writes from the source piece alone.

## Done when

Every check must hold before the job counts as done:

- `all-files-exist`: All four output files exist and are non-empty: posts-draft.md, newsletter-section.md, graphic-briefs.md and ten-pieces.md. Check it by: Run ls -l in ./repurpose-one-into-ten-output/ and confirm each of the four files has size greater than 0.
- `pieces-numbered`: ten-pieces.md heads its pieces Piece 1 to Piece K with no gaps. K is ten, or fewer only when the plan is newsletter only or the source is too thin, with the reason stated in the file. With a volume N, min(N, K) pieces are ordered and the rest are listed under 'Saved for later issues'. Check it by: Run grep -nE '^[#* ]*Piece [0-9]+' ten-pieces.md and confirm the numbers run 1 to K; if K is under ten, find the stated reason; compare the ordered count with the volume input.
- `no-unmarked-gaps`: Every unanswered question or unknown fact in ten-pieces.md is marked in square brackets as [to confirm: ...] or [ADD: ...]; no bare placeholders such as TBD, XXX or <link> remain. Check it by: Run grep -nE 'TBD|XXX|<[a-z ]+>|\?\?\?' ten-pieces.md and confirm no hits; list the bracketed markers with grep -o '\[[^]]*\]'.
- `no-invented-facts`: Every number, count, name and outcome claimed inside a piece's text also appears in the source_piece (a single customer stays 'a customer'; no 'nobody', 'always' or 'fixed it' unless the source says so). Piece and series numbers, schedule days and dates, figures from the link, send_rhythm or volume inputs, and bracketed markers are exempt. Check it by: Take only the text inside each piece (skip headings, the schedule table, '1/' series marks, links and [bracketed] markers), grep it for digits and for nobody|no one|always|fixed|worked, and find each hit and each name in the source_piece.
- `no-copied-runs`: No run of 4 or more consecutive words in ten-pieces.md is copied verbatim from the source_piece, except sentences deliberately quoted in the newsletter pointer. Check it by: Run a script that slides a 4-word window over ten-pieces.md and checks each window against the lowercased source_piece text; list matches and confirm any are inside quotation marks.
- `pointer-length-timing`: If there is a newsletter pointer (source already sent, and the plan is newsletter only or the source is under about 300 words), it appears as one piece only, is at most 60 words and contains no 'my last issue', 'last week' or 'recently' unless the user gave that timing. With no pointer, this passes. Check it by: Count the pointer pieces in ten-pieces.md, run wc -w on the pointer's text and grep -inE 'my last issue|last week|recently' on it; compare any timing words with the inputs.
- `schedule-matches-inputs`: The schedule table starts Day 1 on the earliest send or post day the user gave, or, if they gave none or a vague one, uses Day 1, Day 2 and so on with [to confirm: start date]. With a newsletter, its two pieces share one day (the issue day, if given). No platform has pieces on consecutive days, and every piece is for a platform named in the platforms input. Check it by: Read the table in ten-pieces.md, compare Day 1 and the issue day with the send_rhythm input, and compare each platform name with the platforms input.
- `graphics-conditional`: If the user posts newsletter only, graphic-briefs.md contains the line 'No pictures needed for a newsletter-only plan.' (or one cover brief if they send a separate issue); otherwise it is titled 'Instructions for making the pictures yourself' and briefs only a carousel, quote post and cover image. Check it by: Run grep -n 'No pictures needed' and grep -n 'Instructions for making the pictures yourself' graphic-briefs.md and compare with the platforms input; confirm no image files exist in the folder with ls.

## Try it

> Run the repurpose-one-into-ten autopilot. I post on: <platforms>. I will paste the piece I want to reuse.
