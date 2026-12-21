# Free download and signup page

No email list yet? Get a free-download idea matched to your buyer, its outline, signup page words, a gentle popup and three posts to promote it.

**For:** marketer · **Time:** 40 min · **Needs:** nothing

## Steps

1. **lead-magnets** (coreyhaines31): Choose a free download that suits your buyer and outline what goes in it.
2. **copywriting** (coreyhaines31): Write the words for a page where people swap their email address for the download.
3. **popups** (coreyhaines31): Write one gentle popup that offers the download without nagging.
4. **social** (coreyhaines31): Write three posts that point people to the download.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files exist and are not empty: lead-magnet-plan.md, signup-page-copy.md, popup-text.md, promo-posts.md. Check it by: Run ls -l on the output folder and confirm each of the four files exists with size above 0.
- `plan-three-ideas-one-pick`: lead-magnet-plan.md lists exactly three ideas, names one pick with a stated reason, and gives an outline with a title and 5 to 7 sections. Check it by: Open lead-magnet-plan.md; count the ideas (3), find the pick and its reason, count the outline section headings (5 to 7).
- `every-question-counted`: Every customer question in the user's customer_questions input is either used by the pick or named as left out, and the stated count matches the number of questions given. Check it by: Count the questions in the input (grep -c lines starting with '-'); search lead-magnet-plan.md for each one or an explicit 'left out' note and compare any stated count.
- `signup-page-shape`: signup-page-copy.md has a headline, exactly three bullets, a form with only an email box, a button, and the line saying the file will be emailed and people can unsubscribe any time. Check it by: Open signup-page-copy.md; check the headline, count the bullets (3), confirm the form lists only an email field, and grep -i for 'unsubscribe'.
- `no-invented-facts`: No file states an email count, read or fill-in time, proof, testimonial, quote, statistic or urgency that is absent from the user's inputs. Check it by: grep -n -i -E '[0-9]+ (people|subscribers|minutes|min)|testimonial|only [0-9]+|limited time|hurry' across the four files; every hit must trace to the input text or be removed.
- `popup-shape`: popup-text.md has one headline, one line, one button and a neutral close such as 'No thanks', with a trigger based on the visitor's own action once per visit, and no exit-intent, timer or shaming wording. Check it by: Open popup-text.md; count headline, line, button and close; grep -i -E 'exit|countdown|timer|miss out' and expect no hits.
- `promo-posts-count-and-channels`: promo-posts.md contains exactly three posts, each a different angle, and only for channels named in the input (Instagram and Facebook when none given). Check it by: Open promo-posts.md; count the posts (3); compare each channel named against the channels input.
- `no-unmarked-gaps`: Every missing fact is marked [ADD...] or [to confirm], and the files contain no other placeholder text such as TBD, lorem ipsum or empty brackets. Check it by: grep -n -i -E 'TBD|lorem|\[\]|XXX' across the four files and expect no hits; confirm each blank uses an [ADD...] or [to confirm] marker.

## Try it

> Run the lead-magnet-and-signup-page autopilot. My business is: <what you sell and who buys it>
