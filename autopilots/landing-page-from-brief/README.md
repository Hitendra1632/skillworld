# Landing page from a product description

Turn one paragraph about your product into landing page words, a section-by-section layout, a ready-to-open index.html page that works with screen readers and keyboards and has basic search tags, and a short list of things to confirm before you publish.

**For:** founder · **Time:** 45 min · **Needs:** code execution (optional; if you cannot save files, the page code is shown in chat to copy into a file named index.html)

## Steps

1. **copywriting** (coreyhaines31): Write the words for the page: headline, benefits, how it works, a button and a short list of questions.
2. **frontend-design** (anthropics): Plan the page section by section: order, a simple text sketch of each, colours, fonts and the one memorable thing.
3. **frontend-design** (anthropics): Build one index.html from the copy and the layout that opens by double-clicking it.
4. **seo-technical** (AgriciDaniel): Check index.html for basic search and sharing tags and accessibility, and list what to confirm before publishing.

## Works better connected (optional)

- **Google Drive**: Uses your real quotes, photos and facts. Without it: Uses only what you type as proof.
- **GitHub**: Builds the page inside your existing site. Without it: Saves a standalone page.

## Done when

Every check must hold before the job counts as done:

- `four-outputs-exist`: landing-copy.md, page-layout.md, index.html and publish-checklist.md all exist and are non-empty. Check it by: Run ls -l on the four files and confirm each size is above 0 bytes; if files could not be saved, confirm index.html code was shown in chat.
- `copy-limits-respected`: The page text of landing-copy.md (above 'Notes, not for the page') has at most 3 benefits, 3 steps and 4 questions, with any unsupported slot left as [ADD], and a price line with the user's own figure if any input gives one, else [ADD]. Check it by: Count the items under benefits, how it works and questions above the notes heading. Look for a price in all of the user's inputs, run grep -n -i 'price' landing-copy.md, and confirm the price line quotes that figure, or reads [ADD] when no input has one.
- `no-invented-copy-words`: The page text of landing-copy.md and what index.html says (visible text, title, meta description, sharing tags, alt text) contain none of the words new, variety, free, save or without buying unless the user wrote that word in their inputs. Check it by: Run sed '/Notes, not for the page/,$d' landing-copy.md | grep -n -i -w -E 'new|variety|free|save|without buying' and then python3 -c "import re,html;s=open('index.html').read();b=re.sub(r'(?is)<(style|script)\b.*?</\1>|<!--.*?-->',' ',s);a=re.findall(r'(?i)(?:alt|aria-label)=\"([^\"]*)\"',b)+[v for t in re.findall(r'(?i)<meta[^>]*(?:description|og:title)[^>]*>',b) for v in re.findall(r'content=\"([^\"]*)\"',t)];print(html.unescape(re.sub(r'<[^>]+>',' ',b)+' '.join(['']+a)))" | grep -n -i -w -E 'new|variety|free|save|without buying'; every hit must appear in the user's inputs. The script drops CSS, scripts, tags and other attributes, so font names such as Times New Roman do not count.
- `quotes-and-numbers-match-inputs`: Every customer quote in that page text appears word for word in real_proof or product_description, every number in it appears in one of the user's inputs, and no proof section exists if real_proof was skipped. Check it by: Run the two commands from no-invented-copy-words with grep -n -E '"|“|[0-9]' as the pattern and match each quote and number against all the user's inputs, visitor_action and web_address included. CSS colour and size values and list or step numbering do not count. If real_proof is empty, confirm index.html has no quote or testimonial section.
- `page-is-self-contained`: index.html has no external fonts, scripts, trackers or cookies and no '#' or dead button link; the button's href starts with mailto: or https:// and leads to the visitor_action destination, or the button shows a visible [ADD] note. Check it by: Run grep -n -i -E '<script|src="http|href="http.*(font|css)|@import|document\.cookie|href="#"' index.html and confirm no hits. Read the button's href: it starts with mailto: or https:// and matches the address in visitor_action (adding that prefix is fine), or the button shows [ADD].
- `accessible-structure`: index.html has a title, a meta description, a viewport meta tag, og:title, og:description and og:type, og:url and canonical from web_address (or a visible [ADD] web address note), exactly one h1, headings in non-skipping order, and alt text on every image. Check it by: Run grep -c '<h1' index.html (expect 1), grep -n -E '<title|name="description"|name="viewport"|property="og:|rel="canonical"' index.html, compare og:url and canonical with web_address (if none, find [ADD] in the visible text), list h2-h6 tags in order, and confirm every <img has a non-empty alt (or there are no img tags).
- `gaps-stay-visible`: Every [ADD] in the page text of landing-copy.md and in page-layout.md that is not filled by an input appears visibly in index.html, and every unconfirmed item in publish-checklist.md is marked [to confirm]. Check it by: Run sed '/Notes, not for the page/,$d' landing-copy.md | grep -n -F '[ADD]', then grep -n -F '[ADD]' page-layout.md index.html. Compare the text of each marker and find it in what index.html shows, not inside a comment or attribute only; grep -o -F '[ADD]' file | wc -l counts them. Run grep -n -F '[to confirm]' publish-checklist.md and confirm gaps carry the marker.
- `checklist-contrast-and-verdict`: publish-checklist.md opens with a one-line verdict and gives either a computed contrast ratio for each text and background colour pair or exactly the words 'not measured'. Check it by: Read the first non-heading line of publish-checklist.md for a single verdict sentence; grep -n -i -E 'contrast|not measured' and, if ratios are given, recompute one pair from index.html colours with the WCAG formula to confirm.

## Try it

> Run the landing-page-from-brief autopilot. My product is: <describe what it is, who it is for and what problem it solves>
