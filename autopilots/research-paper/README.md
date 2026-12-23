# Research paper

Find sources, review the literature, polish your draft, critique it and make talk slides.

**For:** student · **Time:** 60 min · **Needs:** internet access (OpenAlex and ERIC are queried live), code execution (python-pptx is optional: without it you get a labelled SIMULATED slides outline)

## Steps

1. **paper-lookup** (K-Dense-AI): Find relevant papers, citations and free full texts where available.
2. **literature-review** (K-Dense-AI): Review the literature on the topic and say how it fits your draft.
3. **research-paper-writing** (Master-cai): Improve the writing of the draft, filling gaps only with your answers.
4. **scholar-evaluation** (K-Dense-AI): Give evidence-based, constructive feedback.
5. **presenting-conference-talks** (Orchestra-Research): Make talk slides and speaker notes from the paper.

## Works better connected (optional)

- **Zotero export**: Starts from the papers you already collected. Without it: Searches public paper indexes.
- **Google Drive**: Reads your draft and notes. Without it: Asks you to attach the draft.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: sources.md, literature-review.md, polished-draft.md and critique.md all exist and are not empty, and the slides exist as talk-slides.pptx or, if python-pptx was unavailable, talk-slides.md. Check it by: List the output folder and check each file is over 0 bytes (ls -l); for slides accept talk-slides.pptx, or talk-slides.md whose first line starts 'SIMULATED slides outline'.
- `sources-queries-and-count`: sources.md lists at least 3 distinct search queries (run, or to be run if offline), and every study listed shows its abstract or a logged lookup result; an offline file starts 'SIMULATED: no live search was run' and may list no studies. Check it by: Open sources.md; count the queries (3 or more). Live run: every study entry has an abstract or a logged Crossref and ERIC result. Offline: the first line starts 'SIMULATED' and every listed study also appears in the 'Your answers (verbatim)' section.
- `no-invented-citations`: Every study cited in literature-review.md, polished-draft.md, critique.md and the slides appears in sources.md, and an offline sources.md lists only sources the user pasted. Check it by: Extract author, year and title of each cited study from the other files and grep for it in sources.md; any unmatched citation fails. If sources.md starts 'SIMULATED', each listed study must also be in its 'Your answers (verbatim)' section.
- `unmarked-gaps`: In polished-draft.md every missing fact, number, title or citation is marked [ADD], [to confirm] or [TO FILL], and the tag counts quoted in critique.md equal the real counts. Check it by: Run grep -o '\[ADD' , grep -o '\[to confirm' and grep -o '\[TO FILL' on polished-draft.md and compare the counts with the counts line in critique.md.
- `draft-numbers-match-inputs`: Every number in polished-draft.md and in the slides appears in the user's answers or in a study line in literature-review.md (slide numbers aside); none is new. Check it by: Extract all numbers from polished-draft.md and the slides; each must be found in the 'Your answers (verbatim)' section of sources.md or in literature-review.md. Any unmatched number fails.
- `study-lines-verbatim`: Each study's one-line summary in critique.md and the slides is word for word identical to its line in literature-review.md, including any negative or limiting clause. Check it by: For each study line in critique.md and the slides, grep the exact line in literature-review.md; a shorter or reworded line fails.
- `critique-check-table`: critique.md has a 'Check against your original' table listing every difference between the current polished-draft.md and the user's draft and answers, and contains no numeric scores. Check it by: Open critique.md and confirm the table heading exists; diff polished-draft.md against the 'Your answers (verbatim)' section of sources.md and confirm each difference is a row; look for numeric ratings such as 7/10 or 'Score: 4' (none allowed); words like 'ACT scores' inside copied study lines are not ratings.
- `slides-fit-and-hedge`: Slide content comes from polished-draft.md, except the topic line on slide 1 and study lines copied word for word from literature-review.md; hedged sentences keep their hedge; notes are no longer than talk_minutes (8 if skipped) x 130 words, and shorter is fine. Check it by: Read the slides and notes (python-pptx or talk-slides.md). Trace each content line to polished-draft.md, the topic in 'Your answers (verbatim)' or literature-review.md. Count notes words: at most talk_minutes x 130. Compare restated claims for dropped hedges such as 'i think' or 'maybe'.

## Try it

> Run the research-paper autopilot for the topic: <my topic>
