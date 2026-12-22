# Launch a product

From a rough idea to positioning, landing-page copy, launch posts and a pitch deck.

**For:** founder · **Time:** 45 min · **Needs:** code execution, python-pptx or pptxgenjs (else outline fallback)

## Steps

1. **idea-refine** (addyosmani): Turn the brief into a sharp one-page concept.
2. **competitive-landscape** (wshobson): List the main alternatives and how this product can stand out.
3. **product-marketing** (coreyhaines31): Write the positioning: audience, problem, promise, proof.
4. **launch** (coreyhaines31): Plan the launch from now to the announcement day, using the person's own timeline.
5. **copywriting** (coreyhaines31): Write the landing page copy from the positioning.
6. **social** (coreyhaines31): Write launch posts for the main social networks.
7. **pptx** (anthropics): Build a short pitch deck. Ask first who will see it (investors, friends, early testers) and choose the slides to suit.

## Works better connected (optional)

- **GitHub**: Reads what is really built, so the copy promises only that. Without it: Uses your description.
- **Google Drive**: Uses your notes and research. Without it: Asks you the questions it needs.
- **Stripe**: Uses your real price and customer numbers if you have them. Without it: Marks price and numbers [to confirm].

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All seven outputs exist in ./launch-a-product-output/ and are non-empty: concept.md, competitors.md, positioning.md, launch-plan.md, landing-page-copy.md, launch-posts.md, and pitch-deck.pptx (or pitch-deck.md when no slide builder was available). Check it by: ls -l ./launch-a-product-output/ and confirm each file has size > 0
- `deck-slide-count`: The pitch deck has at most 8 slides, and the promise from positioning.md appears on exactly one slide. Check it by: unzip -l pitch-deck.pptx and count ppt/slides/slideN.xml (at most 8); unzip -p each slide, strip XML tags, decode entities and join the text runs, then count slides containing the Promise sentence (python-pptx may be used if present). For pitch-deck.md, count top-level slide headings and those whose section contains the sentence
- `no-bare-placeholders`: Every unresolved fact in the outputs carries a tag ([to confirm], [ADD], [link], [date], [example] or [feature status at posting time: to confirm]); the positioning Promise line is not left as [pending choice]. Check it by: grep -n 'pending choice' positioning.md returns nothing; grep -n '\[' on all .md files. Ignore markdown links [text](url) and checkboxes [ ] / [x]; only other bracketed text must be a listed tag
- `price-not-invented`: If the price_idea input was skipped or undecided, landing-page-copy.md and launch-posts.md contain 'Price: [to confirm]' and no currency amount or 'free' offer; if given, any price shown matches the input exactly. Check it by: grep -nE '[$€£]|free' landing-page-copy.md launch-posts.md and compare each hit to the price_idea input text
- `timeline-dates-consistent`: Every date in landing-page-copy.md and launch-posts.md is written 'about ... (suggested)' or 'Early access date to be announced' when no timeline was given, and none is earlier than the landing page go-live phase in launch-plan.md. Check it by: grep -nEi 'date|week|about' on the three files and compare each date with the phase dates in launch-plan.md
- `no-invented-motive-or-claims`: landing-page-copy.md and launch-posts.md contain no sentence giving a reason the maker is building it, no 'I think' line, and no market-wide claim ('most apps', 'everyone') unless the same words appear in product_brief or the user's answers. Check it by: grep -nEi "i think|to find out|most apps|everyone|on my own|alone" on both files; for each hit, search for the same wording in the user's inputs
- `posts-self-contained`: Every post in launch-posts.md states what the product is or does and is labelled with its phase from launch-plan.md; no post says 'is here', 'is live' or 'now available' unless the user said the product is live, or the post's phase in launch-plan.md is at or after early access. Check it by: open launch-posts.md, check each post for a phase label and a description, grep -nEi 'is here|is live|now available', and compare each hit with product_brief and the phase order in launch-plan.md
- `user-terms-and-no-agents-dir`: Product and competitor names in the outputs appear exactly as the user typed them in the inputs, and this run created or changed nothing in an .agents/ directory. Check it by: grep each name from product_brief and known_competitors across outputs for exact spelling; ls -a ./launch-a-product-output/ shows no .agents/; if the working directory has .agents/, fail only if a file in it was modified after concept.md was written (find .agents -newer ./launch-a-product-output/concept.md). Never delete an existing .agents/

## Try it

> Run the launch-a-product autopilot for: <describe my product>
