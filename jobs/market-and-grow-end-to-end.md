# skillworld job: Market and grow, end to end

Workflow `market-and-grow-end-to-end`, version 1.0.0.

Fix your site's search problems, write an article, reuse it, plan a week of content and build a signup page. This is several jobs in a row (3 weeks, about 30 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Audit the site. Feed `website_url` to website_url. Ask for what_changed, key_pages and search_console; never invent. Skippable if they have no website.
   - Use job `seo-site-audit`.
   STOP and ask: Continue, revise, or skip the next one (write one article)?
2. Write one article. Feed `business` to business_description, `website_url` to website_url, and a topic the person picks from seo-site-audit/content-briefs.md (if it exists) to keyword. Ask for my_experience; never invent.
   - Use job `seo-article-from-keyword`.
   STOP and ask: Continue, revise, or skip the next one (reuse it)?
3. Reuse it. Feed seo-article-from-keyword/article.md to source_piece (ask for a piece if missing) and `website_url` to website. Ask for platforms, send_rhythm and voice_sample; never invent.
   - Use job `repurpose-one-into-ten`.
   STOP and ask: Continue, revise, or skip the next one (plan a week)?
4. Plan a week. Feed the article's topic (if there is no article, ask which topic) and `business` to topic_and_audience, `website_url` to website_url, and repurpose-one-into-ten/ten-pieces.md (if it exists) as material already made. Ask for your_facts, goal and channels; never invent.
   - Use job `content-week`.
   STOP and ask: Continue, revise, or skip the next one (collect sign-ups)?
5. Collect sign-ups. Feed `business` to business_and_buyer, `website_url` to website and seo-article-from-keyword/article.md (if it exists) to existing_material. Ask for customer_questions, channels and email_tool; never invent.
   - Use job `lead-magnet-and-signup-page`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
