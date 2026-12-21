# Research paper

Find sources, review the literature, polish your draft, critique it and make talk slides.

**For:** student · **Time:** 60 min · **Needs:** internet access (OpenAlex and ERIC are queried live), code execution (python-pptx is optional: without it you get a labelled SIMULATED slides outline)

## Steps

1. **paper-lookup** (K-Dense-AI): Find relevant papers, citations and free full texts where available.
2. **literature-review** (K-Dense-AI): Review the literature on the topic and say how it fits your draft.
3. **research-paper-writing** (Master-cai): Improve the writing of the draft, filling gaps only with your answers.
4. **scholar-evaluation** (K-Dense-AI): Give evidence-based, constructive feedback.
5. **presenting-conference-talks** (Orchestra-Research): Make talk slides and speaker notes from the paper.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: sources.md, literature-review.md, polished-draft.md and critique.md all exist and are not empty, and the slides exist as talk-slides.pptx or, if python-pptx was unavailable, talk-slides.md. Check it by: List the output folder and check each file is over 0 bytes (ls -l); for slides accept talk-slides.pptx, or talk-slides.md whose first line starts 'SIMULATED slides outline'.
- `sources-queries-and-count`: sources.md lists at least 3 distinct search queries and every relevant study found, and each study entry shows its abstract (or a logged lookup result when none exists). Check it by: Open sources.md; count the listed queries (3 or more) and confirm every study entry has an abstract or a logged Crossref and ERIC result for the missing one.
- `no-invented-citations`: Every study cited in literature-review.md, polished-draft.md, critique.md and the slides appears in sources.md or in the user's pasted draft, and offline runs label every source SIMULATED. Check it by: Extract author, year and title of each cited study from the other files and grep for it in sources.md and the input draft; any unmatched citation fails. If sources.md has no live results, grep it for SIMULATED.
- `unmarked-gaps`: In polished-draft.md every missing fact, number, title or citation is marked [ADD], [to confirm] or [TO FILL], and the tag counts quoted in critique.md equal the real counts. Check it by: Run grep -o '\[ADD' , grep -o '\[to confirm' and grep -o '\[TO FILL' on polished-draft.md and compare the counts with the counts line in critique.md.
- `draft-numbers-match-inputs`: Every number in polished-draft.md and in the slides appears in the user's draft or answers, or in sources.md for study results; none is new. Check it by: Extract all numbers from polished-draft.md and the slides; each must be found in the user's inputs (topic, draft, answers) or in literature-review.md. Any unmatched number fails.
- `study-lines-verbatim`: Each study's one-line summary in critique.md and the slides is word for word identical to its line in literature-review.md, including any negative or limiting clause. Check it by: For each study line in critique.md and the slides, grep the exact line in literature-review.md; a shorter or reworded line fails.
- `critique-check-table`: critique.md has a 'Check against your original' table listing every difference between polished-draft.md and the user's pasted draft, and contains no numeric scores. Check it by: Open critique.md; confirm the table heading exists, diff polished-draft.md against the input draft and confirm each difference is a row, and grep for 'score' or 'x/10' ratings (none allowed).
- `slides-fit-and-hedge`: The slides have content only from polished-draft.md, and if a talk_minutes answer was given the slide count and notes length fit it at about 130 words a minute (8 minutes if skipped). Check it by: Count slides and notes words (python-pptx or the talk-slides.md text), compare with talk_minutes times 130 (default 8 times 130); grep slide titles for the hedges ('i think', 'maybe') present in the draft.

## Try it

> Run the research-paper autopilot for the topic: <my topic>
