# App store launch kit

Get your store listing text, a screenshot plan with captions and a launch-day checklist for your mobile app.

**For:** developer · **Time:** 30 min · **Needs:** nothing

## Steps

1. **app-store-optimization** (alirezarezvani): Write the title, subtitle, search keywords and description for your store page.
2. **app-store-screenshots** (ParthJadhav): Plan store screenshots (fewer if your app has fewer real screens), each with a short caption and one idea it sells.
3. **launch** (coreyhaines31): Turn everything into a day-by-day launch checklist and say whether you are ready.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: store-listing.md, screenshot-plan.md and launch-checklist.md all exist in the output folder and are non-empty. Check it by: ls -l the output folder; each of the three files must have size above 0.
- `listing-char-counts`: store-listing.md shows a character count for each of title, subtitle, keywords and description, and each stated count equals the real length of that text. Check it by: Open store-listing.md and run wc -m (or len() in python3) on each field; compare with the stated count.
- `no-unmarked-store-limits`: Every store limit, fee, uniqueness rule or review time stated in any of the three files is marked [to confirm] or sits in the single 'as I know them; check the store [to confirm]' note. Check it by: grep -n -i -E 'limit|characters|fee|review time|unique' on all three files; each hit must carry [to confirm] or be that single top note.
- `no-invented-claims`: Every feature, speed or quality claim in the listing, captions and idea lines appears in the user's app_brief, screens or real_proof; none of fast, seconds, easy, instantly, one tap appear unless the user used them. Check it by: grep -n -i -E 'fast|seconds|easy|instantly|one tap|never forget' on the three files, then compare each hit and each claim with the user's inputs.
- `no-chat-references-or-rival-names`: No saved file mentions the chat (I, me, you did not say, you approved) and none names a rival app the user listed. Check it by: grep -n -i -E '\bI\b|\bme\b|you did not say|you approved|in chat' on the three files; grep for each rival_apps name in the user's inputs.
- `screenshot-plan-shape`: screenshot-plan.md opens with 'This is a written plan; no images were made', and each planned screen has a caption of 3 to 5 words, a screen to capture and one idea; any unconfirmed screen is [ADD: ...] with no caption. Check it by: Read the first line of screenshot-plan.md; for each screen count caption words with wc -w; grep -c '[ADD:' for unconfirmed screens.
- `checklist-verdict-and-ending`: launch-checklist.md has the verdict as its first heading with a date line beneath it, never says 'not ready', and ends with the full folder path, the three files, exactly one next action and at most 3 open items. Check it by: head -5 launch-checklist.md; grep -i 'not ready'; tail -20 launch-checklist.md and count the next-action and open-item lines.

## Try it

> Run the app-store-launch-kit autopilot. My app is: <describe what it does and who it is for>
