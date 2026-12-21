# Landing page from a product description

Turn one paragraph about your product into landing page words, a section-by-section layout, a ready-to-open index.html page that works with screen readers and keyboards and has basic search tags, and a short list of things to confirm before you publish.

**For:** founder · **Time:** 45 min · **Needs:** code execution (optional; if you cannot save files, the page code is shown in chat to copy into a file named index.html)

## Steps

1. **copywriting** (coreyhaines31): Write the words for the page: headline, benefits, how it works, a button and a short list of questions.
2. **frontend-design** (anthropics): Plan the page section by section: order, a simple text sketch of each, colours, fonts and the one memorable thing.
3. **frontend-design** (anthropics): Build one index.html from the copy and the layout that opens by double-clicking it.
4. **seo-technical** (AgriciDaniel): Check index.html for basic search and sharing tags and accessibility, and list what to confirm before publishing.

## Done when

Every check must hold before the job counts as done:

- `four-outputs-exist`: landing-copy.md, page-layout.md, index.html and publish-checklist.md all exist and are non-empty. Check it by: Run ls -l on the four files and confirm each size is above 0 bytes; if files could not be saved, confirm index.html code was shown in chat.
- `copy-limits-respected`: landing-copy.md has at most 3 benefits, 3 steps and 4 questions, with any unsupported slot left as [ADD], and a price line reading [ADD] unless the user gave a price. Check it by: Open landing-copy.md and count the items under benefits, how it works and questions; grep -n 'price' and confirm it is [ADD] when product_description contains no price.
- `no-invented-copy-words`: landing-copy.md and index.html contain none of the words new, variety, free, save or without buying unless the user wrote that word in their inputs. Check it by: Run grep -n -i -w -E 'new|variety|free|save|without buying' on both files and compare each hit with the user's input text; every hit must appear in the inputs.
- `quotes-and-numbers-match-inputs`: Every customer quote and number on the page appears word for word in real_proof or product_description, and no proof section exists if real_proof was skipped. Check it by: Extract quoted text and digits from landing-copy.md and index.html with grep -n -E '"|[0-9]' and match each against the user's inputs; if real_proof is empty, confirm index.html has no quote or testimonial section.
- `page-is-self-contained`: index.html has no external fonts, scripts, trackers or cookies, no '#' or dead button link, and the button points to the given visitor_action destination or shows an [ADD] note. Check it by: Run grep -n -i -E '<script|src="http|href="http.*(font|css)|@import|cookie|href="#"' index.html and confirm no hits; grep the button href and compare with visitor_action (or confirm [ADD] is visible).
- `accessible-structure`: index.html has a title, a meta description, exactly one h1, headings in non-skipping order, a viewport meta tag, and alt text on every image. Check it by: Run grep -c '<h1' index.html (expect 1), grep -n -E '<title|name="description"|name="viewport"' index.html, list h2-h6 tags in order, and confirm every <img has a non-empty alt (or there are no img tags).
- `gaps-stay-visible`: Every [ADD] in landing-copy.md and page-layout.md that is not filled by an input appears visibly in index.html, and every unconfirmed item in publish-checklist.md is marked [to confirm]. Check it by: Run grep -c '[ADD]' on landing-copy.md, page-layout.md and index.html and confirm each [ADD] from the copy shows in index.html; grep -n 'to confirm' publish-checklist.md and confirm gaps carry the marker.
- `checklist-contrast-and-verdict`: publish-checklist.md opens with a one-line verdict and gives either a computed contrast ratio for each text and background colour pair or exactly the words 'not measured'. Check it by: Read the first non-heading line of publish-checklist.md for a single verdict sentence; grep -n -i -E 'contrast|not measured' and, if ratios are given, recompute one pair from index.html colours with the WCAG formula to confirm.

## Try it

> Run the landing-page-from-brief autopilot. My product is: <describe what it is, who it is for and what problem it solves>
