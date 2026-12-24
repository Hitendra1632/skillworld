# Get your local business found on the map

Turn a few facts about your shop or service into map profile text, a review request, a month of posts and a checklist you can follow.

**For:** founder · **Time:** 30 min · **Needs:** nothing: you paste the facts and update your map profile yourself

## Steps

1. **product-marketing** (coreyhaines31): Put the true facts about your business on one page.
2. **copywriting** (coreyhaines31): Write the text for your map profile.
3. **copywriting** (coreyhaines31): Write how to ask real customers for a review.
4. **social** (coreyhaines31): Plan and write a month of profile posts.
5. **copy-editing** (coreyhaines31): Check every word is clear and true.
6. **doc-coauthoring** (anthropics): Give you a checklist for setting up the profile.
7. **doc-coauthoring** (anthropics): Tell you what happens now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `description-length`: The description in profile-text.md is under 750 characters. Check it by: Copy the description alone and count with wc -m.
- `facts-only`: Every price, time, date and number claimed about the business is in the person's input, or is marked [to confirm] or [ADD: ...]. Check it by: grep -nE '[0-9]' on the three text files and compare each claim with the input; ignore week numbers, list numbers and character counts.
- `month-posts`: month-of-posts.md has eight posts across Week 1 to Week 4. Check it by: Count the post headings and week labels.
- `fair-reviews`: review-request.md contains [REVIEW LINK] or a link the person gave, and offers no reward for a review. Check it by: grep for the link, then read the file for any discount, gift or prize.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the get-found-locally autopilot. My business is <what you do> in <area, city>.
