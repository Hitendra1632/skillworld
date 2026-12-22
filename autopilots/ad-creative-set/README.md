# Ad creative set

Get five different ad ideas (each one a different reason to buy, built from what your customers said), with headlines, text that fits each platform, and a brief for each picture.

**For:** marketer · **Time:** 45 min · **Needs:** nothing

## Steps

1. **product-marketing** (coreyhaines31): Write down who the product is for, what it promises, and what makes it different, so every ad starts from the same facts.
2. **customer-research** (coreyhaines31): Pull the exact phrases, pains, wishes and objections out of the customer words.
3. **ad-creative** (coreyhaines31): Write five ad ideas (each one a different reason to buy; the technical word is 'angle'), numbered 1 to 5, with headlines and text that fit the platform limits, and say which customer quote each one comes from.
4. **image** (coreyhaines31): Write a clear brief for the picture that goes with each angle.
5. **copy-editing** (coreyhaines31): Tighten the ad copy and check every line still fits its limit.

## Works better connected (optional)

- **Google Drive**: Uses your real brand notes and product facts. Without it: Asks you to paste the facts and brand notes.
- **Google Analytics**: Shows which pages and audiences already bring buyers. Without it: Writes the ads from what you tell it about your audience.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are non-empty: product-context.md, customer-language.md, ad-angles-and-copy.md, image-briefs.md, ad-set-final.md. Check it by: Run ls -l in the output folder; each of the five names must be listed with size above 0.
- `five-angles`: ad-angles-and-copy.md contains exactly five numbered ad angles (1 to 5), each naming its source quote Q number or marked as built from owner-stated facts only. Check it by: Open ad-angles-and-copy.md and count the numbered angle headings (grep -cE '^#+ .*[1-5]' or read the list); there must be 5, each with a Q number or a 'Use today' label.
- `platform-limits`: Every ad field in ad-set-final.md is labelled 'Platform field: text' and is within its limit (Meta main text 125, headline 40, description 30; Google headline 30, description 90; LinkedIn intro 150, headline 70, description 100; TikTok ad text 80), and every chosen platform has at least one labelled field. Check it by: Run a Python script that extracts each labelled field (such as 'Meta headline:' or 'TikTok ad text:') from ad-set-final.md, takes len() of the text without any trailing [count], and compares it to that limit. Fail if any field is over, any ad text is unlabelled, or a platform named in the platforms input has no labelled field.
- `quotes-verbatim`: Every quoted customer phrase in customer-language.md and ad-set-final.md appears word for word in the customer_words input. Check it by: For each text in quote marks or tagged Q1, Q2..., run grep -F with the exact string against the user's pasted customer words; every one must match.
- `no-unsourced-claims`: The Use today ads, and the non-quoted words of any Ready to use ads, in ad-set-final.md contain no product fact, quality word (such as reusable, washable, eco-friendly, handmade, best-seller) or buyer action that is absent from the user's inputs. Check it by: grep -iE for those quality words and any other adjective in those lines against the product_and_offer, offer_details and product_facts inputs; any word not found in the inputs fails.
- `no-open-placeholders`: Any '[to confirm]' left in product-context.md sits only where the owner gave no input, and no '[to confirm]' remains in ad-set-final.md. Check it by: Run grep -nF '[to confirm]' product-context.md ad-set-final.md. ad-set-final.md must have no hit. In product-context.md ignore the legend line (the one starting '[to confirm] ='); every other hit must sit where the owner gave no input.
- `permission-gate`: ad-set-final.md opens with a 'Do not publish until' list naming exactly the Q numbers used in quote ads whose authors have not agreed. If there are any, it gives the number of people and the file has a permission message ending 'Reply yes or no.'; if there are none, the list says 'nothing needed for quote permission' and there is no permission message. Check it by: Read the first heading in ad-set-final.md for 'Do not publish until'. Compare its Q numbers with those in the After permission ads and with the quote_permission answer (skipped means not asked; 'none' customer words means no Q numbers). Run grep -F 'Reply yes or no.' ad-set-final.md: a hit only when that set is not empty.
- `picture-briefs-match`: image-briefs.md has one brief per angle with a size and an exact word count for any picture text, and each 'quote text' is a fragment of the cited quote. Check it by: Count the briefs in image-briefs.md against the five angles; run a script to count words in each picture text and compare to the stated count; grep -F each quote fragment against customer-language.md.

## Try it

> Run the ad-creative-set autopilot. I am advertising: <product and price>. I will paste my customer reviews when asked.
