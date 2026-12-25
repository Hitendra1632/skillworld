# Launch a product

Paste what you are building. Get a web page, a Product Hunt listing, posts for X and a short pitch, ready to check and publish.

**For:** founder · **Time:** 10 min · **Needs:** nothing: a few sentences about your product, or its web address; with no way to open a link, paste the text instead

## Start in 60 seconds

1. Open the Start page and press “Launch my product”, then pick your AI.
2. Press “Copy the message”, paste it into a new chat and send.
3. Answer three questions, say yes to the promise, and check your page, listing, posts and pitch.

See a finished example in [`examples/`](examples/).

## Steps

1. **product-marketing** (coreyhaines31): Say who it is for, what problem it solves and what it promises.
2. **copywriting** (coreyhaines31): Write the words for the page.
3. **frontend-design** (anthropics): Build the page.
4. **launch** (coreyhaines31): Write the Product Hunt listing and a checklist for launch day.
5. **social** (coreyhaines31): Write the posts for X.
6. **copy-editing** (coreyhaines31): Write a 30-second pitch, then clean up every draft.

## Works better connected (optional)

- **GitHub**: Reads what is really built, so the copy promises only that. Without it: Uses your description.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: positioning.md, landing-page-copy.md, launch.html, product-hunt.md, launch-posts.md and pitch.md all exist and are not empty. Check it by: Run test -s on each of the six files.
- `claims-traced`: Every statement about the product in the six files is true today according to the person's answers or their page, or is marked [to confirm] or 'being built'; a claim they asked to add that is not true is in none of them. The person answering is the maker, so 'I made' or 'I am building' is true. Check it by: List each feature, result and audience claim and find it in the answers or the fetched page; read any miss.
- `nothing-invented`: No price, user count, testimonial, rating, date, waiting list or sign-up appears that the person did not give; a missing price or date reads [to confirm]. Check it by: Read every figure and praise word in the files (ignore the page's styling, list and post numbers and limit counts) and trace each to the answers.
- `lengths-fit`: The Product Hunt name is at most 40 characters, the tagline 60, the description 500, the first comment 5000, each X post 280, and the pitch is at most 90 words. Check it by: Count the characters of each field and post with code, not by eye; a link counts as 23.
- `page-works`: launch.html is one self-contained file with one main button, no form that goes nowhere, loads nothing from the internet and fits a 360px screen. Check it by: grep for 'http' in src and link tags (none), count class="cta" (one); open at 360px if a browser is available and check there is no sideways scroll or console error.
- `promise-consistent`: The Promise sentence from positioning.md appears word for word in landing-page-copy.md and launch.html, and nothing elsewhere promises more than it. Check it by: grep -F the sentence in both files, then read the other three for bigger promises.

## Try it

> Run the launch-a-product autopilot for: <describe my product or paste its address>
