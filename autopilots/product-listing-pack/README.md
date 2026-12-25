# List a product for sale online

Turn plain product facts into shop listings, a photo plan, search words and launch posts you can paste in yourself.

**For:** marketer · **Time:** 30 min · **Needs:** nothing: paste what you know; you take the photos and publish the listings yourself

## Steps

1. **product-marketing** (coreyhaines31): Write down only what is true about your product.
2. **content-strategy** (coreyhaines31): Pick the words buyers might type to find it.
3. **copywriting** (coreyhaines31): Write a listing for each shop.
4. **image** (coreyhaines31): Plan the photos to take or make.
5. **social** (coreyhaines31): Draft your launch posts.
6. **copy-editing** (coreyhaines31): Catch claims you cannot back up.
7. **doc-coauthoring** (anthropics): Tell you what to do next.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven files exist and are not empty. Check it by: Run test -s on each file.
- `shops-covered`: listings.md has a section with a title and description for each shop named (one general section if none was named). Check it by: Run grep '^#' listings.md and compare with the shops input.
- `no-invented-numbers`: Every price, size, weight or quantity in listings.md and launch-posts.md appears in the input, or is an [ADD: ...] gap. Check it by: grep -nE '[0-9]' both files and find each figure in facts.md as 'you said'; ignore list numbering and limits pasted in shop_rules.
- `words-labelled`: search-words.md says its phrases are ideas, not measured, and gives no search volumes. Check it by: Open the file; grep -i 'not measured'.
- `shots-listed`: image-brief.md lists 5 shots, each with alt text. Check it by: Count the shot headings and 'Alt text' lines.
- `gaps-listed`: Every [ADD: ...] left in listings.md or launch-posts.md is also listed in listing-check.md. Check it by: grep -oh '\[ADD:[^]]*\]' on the files and find each in listing-check.md.
- `next-clear`: next-steps.md has headings What happens now, Today, This week and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the product-listing-pack autopilot. I am selling <product> on <shop>. I will paste what I know about it.
