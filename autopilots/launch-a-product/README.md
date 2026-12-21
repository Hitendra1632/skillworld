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

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All seven outputs exist in ./launch-a-product-output/ and are non-empty: concept.md, competitors.md, positioning.md, launch-plan.md, landing-page-copy.md, launch-posts.md, and pitch-deck.pptx (or pitch-deck.md when no slide builder was available). Check it by: ls -l ./launch-a-product-output/ and confirm each file has size > 0
- `deck-slide-count`: The pitch deck has at most 8 slides, and the promise from positioning.md appears on exactly one slide. Check it by: python-pptx: len(Presentation(path).slides) <= 8 and count slides whose text contains the promise sentence (for pitch-deck.md, count top-level slide headings)
- `no-bare-placeholders`: Every unresolved fact in the outputs carries a tag ([to confirm], [ADD], [link], [date], [example] or [feature status at posting time: to confirm]); the positioning Promise line is not left as [pending choice]. Check it by: grep -n 'pending choice' positioning.md returns nothing; grep -n '\[' on all .md files and check each bracket is one of the listed tags
- `price-not-invented`: If the price_idea input was skipped or undecided, landing-page-copy.md and launch-posts.md contain 'Price: [to confirm]' and no currency amount or 'free' offer; if given, any price shown matches the input exactly. Check it by: grep -nE '[$€£]|free' landing-page-copy.md launch-posts.md and compare each hit to the price_idea input text
- `timeline-dates-consistent`: Every date in landing-page-copy.md and launch-posts.md is written 'about ... (suggested)' or 'Early access date to be announced' when no timeline was given, and none is earlier than the landing page go-live phase in launch-plan.md. Check it by: grep -nEi 'date|week|about' on the three files and compare each date with the phase dates in launch-plan.md
- `no-invented-motive-or-claims`: landing-page-copy.md and launch-posts.md contain no sentence giving a reason the maker is building it, no 'I think' line, and no market-wide claim ('most apps', 'everyone') unless the same words appear in product_brief or the user's answers. Check it by: grep -nEi "i think|to find out|most apps|everyone|on my own|alone" on both files; for each hit, search for the same wording in the user's inputs
- `posts-self-contained`: Every post in launch-posts.md states what the product is or does and is labelled with its phase from launch-plan.md; no post says 'is here', 'is live' or 'now available' unless launch-plan.md says early access has started. Check it by: open launch-posts.md, check each post for a phase label and a description, and grep -nEi 'is here|is live|now available'
- `user-terms-and-no-agents-dir`: Product and competitor names in the outputs appear exactly as the user typed them in the inputs, and no .agents/ directory was created. Check it by: grep each name from product_brief and known_competitors across outputs for exact spelling; ls -a ./launch-a-product-output/ and the working directory shows no .agents/

## Try it

> Run the launch-a-product autopilot for: <describe my product>
