# Refresh my website

Take the website you already have and get a redesigned version that keeps your words and links but no longer looks like a template.

**For:** founder · **Time:** 60 min · **Needs:** code execution

## Steps

1. **unslop** (heydamir): Save an untouched copy of the page before anything changes.
2. **unslop** (heydamir): List what makes the page look generic and propose a direction.
3. **unslop** (heydamir): Rebuild the page's look on a copy, keeping your words and links.
4. **hairline-create** (lucasmarkes): Offer one small interactive line drawing that suits the product.
5. **impeccable** (pbakaus): Check readability, keyboard use and phone width, and list what changed.

## Works better connected (optional)

- **GitHub**: Reads the site's project files from your repository. Without it: Works from the file, folder or address you give.
- **Figma**: Matches colours and type to designs you already have. Without it: Takes the look from your page and product.
- **21st.dev**: Finds ready-made page sections to borrow from. Without it: Builds every section itself.

## Done when

Every check must hold before the job counts as done:

- `original-untouched`: original.html has the same content as the input page. Check it by: Compare hashes (sha256) of the input and original.html; for an address, of the first saved copy.
- `links-kept`: Every link and form target in original.html exists in index.html, or is listed as an approved change. Form field names and methods are unchanged. Check it by: Extract href and action values from both files with python and compare.
- `no-new-numbers`: Every price and number in index.html's visible text appears in original.html or in the person's answers. Check it by: Extract numbers from the visible text of both with python and compare.
- `no-sideways-scroll`: There is no sideways scrolling at 375, 768 and 1280 px. Check it by: Load index.html in a headless browser at each width and compare scrollWidth with the width. Without a browser this cannot be checked and fails as cant_check.
- `text-contrast`: Body text contrast is at least 4.5 to 1. Check it by: Compute the ratio from the text and background colours.
- `every-sign-resolved`: Every numbered sign in site-audit.md is marked Fixed, or Kept with a reason. Check it by: Read the list and check each line.
- `three-colours`: The colours in index.html are the approved base, support and accent, their steps, and status colours only. Check it by: List every colour in the file's CSS with Python (hex, rgb, hsl and named) and match each to one of the approved colours or a status use. Fallback values that a bundled animation replaces with these variables do not count.

## Try it

> Run the refresh-my-website autopilot. My page is: <file or address>. Visitors should: <one action>.
