# RUN-NOTES: thesis-or-long-paper (conductor played by an agent, fictional user)

## Result
Ran all 6 stages end to end with 3 non-default gate branches (scope no, outline revise, chapter another) and a resume test. It completes, but only as a scaffold: with no network and no file-building tools, sources are placeholders, chapters are 1-paragraph samples, slides are an outline. Nothing published or sent.

## Broken or weak handoffs
1. `sources`: three skills marked parallel, but there is no hand-off order: scholar-evaluation has nothing to evaluate until paper-lookup returns real papers. Parallel is wrong for scholar-evaluation.
2. `sources` has no gate, so nothing forces the person to run real searches before `outline`. I stopped under rule 4, but the stage can pass with only placeholders.
3. `polish` -> `scholar-evaluation` "Check the citations": the skill is a developmental review / rubric auditor, forbids prestige and citation-count judgments, no DOI check. It does not verify citations. literature-review (verify citations) or paper-lookup (identifier resolution) fit better.
4. `polish` autopilot writes to `./make-writing-human-output/`, not `./thesis-or-long-paper/`; the conductor never says to copy results back. The autopilot also needs a `draft`: no instruction says which chapter or all.
5. `chapter` has no way to say which chapter is next and no loop counter; STATE.md has no "chapters done / remaining" field.
6. `defence` -> presenting-conference-talks assumes a compiled paper, Beamer/LaTeX and an ML conference; pptx assumes pptxgenjs/node. A thesis defence needs neither.

## Skills that did not fit their stage
- interview-me: interactive and refuses non-interactive runs (fine here as a live stage, but fails if a conductor is run as a subagent or scheduled). Good fit otherwise.
- paper-lookup, literature-review: need network + curl/requests (and literature-review wants Pandoc/XeLaTeX for PDF). Simulated.
- research-paper-writing: written for ML/CV/NLP papers (Introduction guide is "SOTA methods fail"; Experiments guide). Only its general rules (paragraph message, reverse outline, claim-evidence map) transfer to a policy/social-science thesis. Weak fit for the audience `student` in general.
- presenting-conference-talks / pptx: could not build .pptx (python-pptx not installed). Outline written instead.

## Simulated
All source entries (EX-1..EX-5), the literature review content, interview answers, chapters, slides. No real paper, author, statistic or quote was invented.

## Suggested edits to orchestration.json
1. stage `sources`: set `"parallel": false`, order `paper-lookup`, `literature-review`, then replace `scholar-evaluation` with `literature-review` goal "Verify every citation (DOI check) and flag any unverifiable entry"; add a gate `{"ask":"Have you reviewed the real sources and are they the ones you will cite?","options":{"yes":"outline","no":"sources"}}`.
2. stage `polish`: change the second run item to `{"skill":"literature-review","goal":"Check the citations: verify each DOI and reference format."}` (skill is in the final set); add a `goal` to the autopilot item: "Run on one chapter at a time; copy final.md results into ./thesis-or-long-paper/".
3. stage `chapter`: add goal text "Ask which chapter from outline.md; adapt the skill's ML-oriented guides to the person's field; keep a list of chapters done in STATE.md."
4. stage `defence`: replace `presenting-conference-talks` goal with "Use only for the structure of the talk and speaker notes; skip Beamer/LaTeX"; keep `pptx`; add fallback "if no pptx tooling, write slides.md outline".
5. templates/STATE.md: add fields "Chapters done:", "Offline tasks for the person:".

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
