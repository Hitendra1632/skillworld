# Turn one piece into ten

Take one article, video script or newsletter you already made and get ten ready-to-post pieces for different platforms, with picture briefs.

**For:** creator · **Time:** 40 min · **Needs:** nothing

## Steps

1. **social** (coreyhaines31): Pick the best parts of your piece and write up to eight short pieces for the places you named: text posts and a numbered series of short messages, plus, only if you post there, a swipe-through post (a carousel), short video scripts and a one-sentence quote picture. Newsletter only: one pointer (a short note that quotes a line from the issue you already sent and says where to find it) plus at most two short notes.
2. **copywriting** (coreyhaines31): Write a newsletter section and three subject lines (or three section headings if it goes inside her usual issue), all from the same piece. Add a two-sentence blurb only if she named a profile, bio or social account.
3. **image** (coreyhaines31): Write short briefs for the pictures that go with the posts, only where she has a place to use them.
4. **copy-editing** (coreyhaines31): Tighten all ten pieces, put them in one file in posting order, and tell her the first thing to send and on which day.

## Done when

Every check must hold before the job counts as done:

- `all-files-exist`: All four output files exist and are non-empty: posts-draft.md, newsletter-section.md, graphic-briefs.md and ten-pieces.md. Check it by: Run ls -l in /repurpose-one-into-ten-output/ and confirm each of the four files has size greater than 0.
- `pieces-numbered`: ten-pieces.md numbers its pieces 1 to 10 with no gaps, or, if the user gave a volume N, orders exactly N pieces and lists the rest under 'Saved for later issues'. Check it by: Run grep -nE '^(#+ *)?(Piece )?[0-9]+[.:)]' ten-pieces.md, count distinct numbers, and compare with ten or with the volume input.
- `no-unmarked-gaps`: Every unanswered question or unknown fact in ten-pieces.md is marked in square brackets as [to confirm: ...] or [ADD: ...]; no bare placeholders such as TBD, XXX or <link> remain. Check it by: Run grep -nE 'TBD|XXX|<[a-z ]+>|\?\?\?' ten-pieces.md and confirm no hits; list the bracketed markers with grep -o '\[[^]]*\]'.
- `no-invented-facts`: Every number, count, name and outcome stated in ten-pieces.md also appears in the source_piece (a single customer stays 'a customer'; no 'nobody', 'always' or 'fixed it' unless the source says so). Check it by: Extract digits and nouns with grep -oE '[0-9][0-9,.%]*' ten-pieces.md and grep -inE 'nobody|no one|always|fixed|worked' ten-pieces.md, then search each in the pasted source_piece.
- `no-copied-runs`: No run of 4 or more consecutive words in ten-pieces.md is copied verbatim from the source_piece, except sentences deliberately quoted in the newsletter pointer. Check it by: Run a script that slides a 4-word window over ten-pieces.md and checks each window against the lowercased source_piece text; list matches and confirm any are inside quotation marks.
- `pointer-length-timing`: If the source was a sent newsletter under about 300 words, piece 9 is at most 60 words and contains no 'my last issue', 'last week' or 'recently' unless the user gave that timing. Check it by: Run wc -w on piece 9's text and grep -inE 'my last issue|last week|recently' on it; compare any timing words with the inputs.
- `schedule-matches-inputs`: The schedule table in ten-pieces.md starts Day 1 on the send_rhythm day the user gave, places piece 10 on piece 9's day, and never puts two pieces for one platform on consecutive days; every piece is for a platform named in the platforms input. Check it by: Open ten-pieces.md, read the table, compare Day 1 with the send_rhythm input, and compare each platform name with the platforms input.
- `graphics-conditional`: If the user posts newsletter only, graphic-briefs.md contains the line 'No pictures needed for a newsletter-only plan.' (or one cover brief if she sends a separate issue); otherwise it is titled 'Instructions for making the pictures yourself' and briefs only a carousel, quote post and cover image. Check it by: Run grep -n 'No pictures needed' and grep -n 'Instructions for making the pictures yourself' graphic-briefs.md and compare with the platforms input; confirm no image files exist in the folder with ls.

## Try it

> Run the repurpose-one-into-ten autopilot. I post on: <platforms>. I will paste the piece I want to reuse.
