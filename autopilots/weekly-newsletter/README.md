# Write this week's newsletter, with sources

Give a topic and links, get a sourced newsletter issue, subject lines and short posts to promote it. You send everything yourself.

**For:** creator · **Time:** 45 min · **Needs:** nothing: paste your links or their text; with web search Claude can also open public pages

## Steps

1. **content-strategy** (coreyhaines31): Pick one clear angle and outline the issue.
2. **literature-review** (K-Dense-AI): Note what each source really says.
3. **copywriting** (coreyhaines31): Write the issue.
4. **copy-editing** (coreyhaines31): Tighten it and check claims against the notes.
5. **copywriting** (coreyhaines31): Give subject lines to choose from.
6. **social** (coreyhaines31): Turn the issue into posts you can paste.
7. **doc-coauthoring** (anthropics): Tell you what happens now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six files exist and are not empty. Check it by: Run test -s on each file.
- `sources-labelled`: Every claim in source-notes.md has a link or 'pasted' source and an 'opened', 'pasted' or 'unverified' label, or is marked 'no source' and 'unverified'; with no sources the file says 'No sources checked'. Check it by: Read each entry in source-notes.md.
- `links-traced`: Every web address in newsletter.md also appears in source-notes.md or in what you pasted. Check it by: grep -ohE 'https?://[^ )]+' newsletter.md, then find each in source-notes.md or the input.
- `numbers-traced`: Every factual number in newsletter.md and social-posts.md is in source-notes.md or your inputs, or is marked [check this]. Check it by: grep -ohE '[0-9]+' on both files and find each one; read any miss (list numbering does not count).
- `subjects-five`: subject-lines.md has five subject lines, each under 60 characters. Check it by: Open subject-lines.md and count the characters of each line.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the weekly-newsletter autopilot. This week's topic is <topic>, for <readers>. I will paste my links.
