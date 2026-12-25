# Brand kit

A voice guide, visual rules, a colour and font theme, a banner design sheet (to build in Canva) and a printable poster.

**For:** founder · **Time:** 40 min · **Needs:** code execution (a PDF library, or the ability to hand-write a PDF, is helpful but optional)

## Steps

1. **brand** (nextlevelbuilder): Define the brand voice, messaging and visual identity.
2. **theme-factory** (anthropics): Pick one ready-made colour and font theme that fits the brand, and say why.
3. **visual-design-foundations** (wshobson): Set typography, colour, spacing and icon rules.
4. **banner-design** (nextlevelbuilder): Design a banner for social media and the website.
5. **canvas-design** (anthropics): Create a poster as a PDF using the theme, and show the person a picture of it before approval.

## Works better connected (optional)

- **Google Drive**: Uses your existing logo notes, price list and photos. Without it: Asks you to describe or attach them.
- **Figma**: Matches colours and type to designs you already have. Without it: Proposes a look from your description.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All five output files exist and are non-empty: brand-guide.md, theme-choice.md, visual-rules.md, banner-brief.md and poster.pdf (or poster.md only if no PDF could be made). Check it by: Run ls -l on the output folder and confirm each file has size above 0.
- `no-unmarked-placeholders`: No output contains a bracketed placeholder other than [to confirm] for half-given details, and every [to confirm] sits on a line about a detail the user half-gave. Check it by: Run grep -n '\[' on the .md files (poster.md included) and, if poster.pdf exists, pdftotext poster.pdf - | grep -n '\['; each hit must be [to confirm] tied to a half-given input. With no poster.pdf because none could be made, the poster.md result stands for the poster.
- `no-invented-facts`: Every price, pickup day, time, place, handle, phone number and made-from claim in the outputs appears in the user's inputs. Check it by: Extract each such item from the output files and grep for it in the user's input text; any item with no match fails.
- `theme-hex-and-fonts`: theme-choice.md lists at least 3 hex codes (# followed by 6 hex digits) and has a 'Heading font' line and a 'Body font' line. Check it by: grep -E -c '#[0-9A-Fa-f]{6}' theme-choice.md (at least 3) and grep -n -E 'Heading font|Body font' theme-choice.md (both present).
- `accent-limit-and-contrast`: visual-rules.md states at most 3 accent colours per piece and names which accent colours are too light for text (contrast below 4.5 to 1). Check it by: grep -n -i -E 'accent|4\.5' visual-rules.md; open it and confirm the 3-accent limit and the too-light list are both written.
- `banner-colours-from-theme`: Every hex code in banner-brief.md also appears in theme-choice.md. Check it by: Collect hex codes with grep -o -E '#[0-9A-Fa-f]{6}' from both files and confirm the banner set is a subset of the theme set.
- `poster-format-and-sizes`: poster.pdf is a single page of the size the user asked for in extras (A4 if they named none), its big line (business name, or what they sell if there is no name) is at least 54 pt and every other text line at least 20 pt. If no PDF could be made and poster.md was saved instead, it passes when poster.md states that page size, a big line of at least 54 pt and other lines of at least 20 pt. Check it by: Run pdfinfo poster.pdf and compare the page count and size with the size asked for; run pdftotext -bbox or a PDF text-size dump (for example python3 with pdfplumber) and check font sizes. With no poster.pdf, open poster.md and read the stated page size and point sizes.
- `poster-text-matches-brand`: Every line of words printed on the poster (poster.pdf, or poster.md if no PDF could be made) appears in brand-guide.md or the user's answers, including answers given during the run, with the same ordering wording. Check it by: Run pdftotext poster.pdf - (with no PDF, open poster.md and take only the printed poster lines). Join lines that are one wrapped sentence, ignore capitals, spacing, punctuation and [to confirm], then confirm the words of each line appear in brand-guide.md or the user's answers. A price label such as "Loaf $8" matches if the item and amount were given together.

## Try it

> Run the brand-kit autopilot for: <my business>
