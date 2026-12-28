# skillworld job: Turn one idea into a month of content

Workflow `month-of-content`, version 1.0.0.

Start with one idea and get a short video, ten posts, up to four finished weeks of content and a weekly newsletter. This is several jobs in a row (4 weeks, about 30 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Make a short video. Feed `idea` to idea and viewer, and `your_take` to your_take. Ask for voice, length and sources. If the computer cannot make the video, the script is still enough for the next stage; say so.
   - Use job `idea-to-short-video`.
   STOP and ask: Continue, revise, or skip the next one (turn it into ten posts)?
2. Turn it into ten posts. Feed idea-to-short-video/script.md to source_piece. Ask for platforms, send_rhythm and website. Keep every fact marker from research-notes.md. If a video was made, give it the first day in the schedule.
   - Use job `repurpose-one-into-ten`.
   STOP and ask: Continue, revise, or skip the next one (write one week)?
3. Write one week. Week 1: feed `idea` and `your_take`, then ask for more facts; two lines cannot fill an article. Later weeks: offer angles from ten-pieces.md that have not been an article yet, and ask for new facts. Start after the last ten-pieces date. Read every sentence against what the person said: invented statements count, not only numbers. Move last week's output away first. Save in content-week-1, content-week-2.
   - Use job `content-week`.
   STOP and ask: Another week (up to four), revise this one, or go on to the newsletter?
4. Every week: the newsletter. Repeats weekly. Feed the latest content-week article.md to sources as pasted text, and its topic to topic. Ask for readers. Use this instead of that week's newsletter.md. With no new article since the last issue, make a new week first or ask for a new source. The person sends it.
   - Use job `weekly-newsletter`.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
