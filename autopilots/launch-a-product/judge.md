# Is the job really done?

The judge checks the finished files, not the memory of making them. Each line is pass or fail, with evidence; a line that cannot be checked fails.
A failed line sends the step that wrote the file back, at most twice. If it still fails, the person is told which check and which step, and is offered a
failure report (a GitHub issue they choose to send; nothing is filed without them).

| # | Pass when | How to check | Step to redo |
|--:|---|---|---|
| 1 | positioning.md, landing-page-copy.md, launch.html, product-hunt.md, launch-posts.md and pitch.md all exist and are not empty. | Run test -s on each of the six files. | the step that writes the missing file |
| 2 | Every statement about the product in the six files is true today according to the person's answers or their page, or is marked [to confirm] or 'being built'; a claim they asked to add that is not true is in none of them. The person answering is the maker, so 'I made' or 'I am building' is true. | List each feature, result and audience claim and find it in the answers or the fetched page; read any miss. | the step that wrote the claim |
| 3 | No price, user count, testimonial, rating, date, waiting list or sign-up appears that the person did not give; a missing price or date reads [to confirm]. | Read every figure and praise word in the files (ignore the page's styling, list and post numbers and limit counts) and trace each to the answers. | the step that wrote it |
| 4 | The Product Hunt name is at most 40 characters, the tagline 60, the description 500, the first comment 5000, each X post 280, and the pitch is at most 90 words. | Count the characters of each field and post with code, not by eye; a link counts as 23. | listing or posts |
| 5 | launch.html is one self-contained file with one main button, no form that goes nowhere, loads nothing from the internet and fits a 360px screen. | grep for 'http' in src and link tags (none), count class="cta" (one); open at 360px if a browser is available and check there is no sideways scroll or console error. | page |
| 6 | The Promise sentence from positioning.md appears word for word in landing-page-copy.md and launch.html, and nothing elsewhere promises more than it. | grep -F the sentence in both files, then read the other three for bigger promises. | landing or page |
