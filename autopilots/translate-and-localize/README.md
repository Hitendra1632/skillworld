# Translate and localize

Translate your app, site or document text so it reads naturally, with names, links and fill-in codes left intact.

**For:** everyday · **Time:** 20 min · **Needs:** code execution

## Steps

1. **baoyu-translate** (JimLiu): Agree the key words before translating.
2. **baoyu-translate** (JimLiu): Translate every string.
3. **copy-editing** (coreyhaines31): Check meaning against the source and tighten.
4. **avoid-ai-writing** (wshobson): Remove stiff, machine-sounding phrasing.
5. **copy-editing** (coreyhaines31): Run the mechanical checks and write what a person should still look at.

## Works better connected (optional)

- **Google Drive**: Picks up your text files and earlier translations so wording matches. Without it: Asks you to paste or attach the text.
- **Notion**: Reads the pages you want translated straight from your workspace. Without it: Asks you to paste or attach the text.
- **Your glossary file**: Uses your own approved words. Without it: Proposes a word list and asks you to approve it.

## Done when

Every check must hold before the job counts as done:

- `all-strings`: translations.csv has one row for every source string, in the same order with the same keys, and no empty translation. Check it by: compare keys and count with the source file
- `placeholders-unchanged`: For every key the placeholders, tags, links, email addresses and numbers in translation are the same as in source. Check it by: a script extracting {..}, %x, <..>, URLs and digits from both columns and comparing the sorted lists
- `glossary-consistent`: Wherever a source string contains a glossary term, its translation contains the glossary translation (case ignored), or a short form the person approved, written in that term's note column. Check it by: script over glossary.csv and translations.csv; list any mismatch and the reason in translation-notes.md counts only for grammatical forms and for a short form the person approved in the glossary note
- `lengths-ok`: Every translation with a limit is no longer than the limit, or its key is listed as over-limit in translation-notes.md for the person to decide. Check it by: count characters per row and compare with the limit column
- `source-intact`: The source column of translations.csv equals the original strings character for character. Check it by: compare with the input file
- `notes-honest`: translation-notes.md names the target language and country and says whether a native speaker checked it. Check it by: read translation-notes.md

## Try it

> Run the translate-and-localize autopilot: <text> into <language>
