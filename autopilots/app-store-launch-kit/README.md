# App store launch kit

Get your store listing text, a screenshot plan with captions and a launch-day checklist for your mobile app.

**For:** developer · **Time:** 30 min · **Needs:** nothing

## Steps

1. **app-store-optimization** (alirezarezvani): Write the title, subtitle, search keywords and description for your store page (Google Play gets a title, short description and description).
2. **app-store-screenshots** (ParthJadhav): Plan store screenshots (fewer if your app has fewer real screens), each with a short caption and one idea it sells.
3. **launch** (coreyhaines31): Turn everything into a day-by-day launch checklist and say whether you are ready.

## Works better connected (optional)

- **App Store Connect**: Starts from your current listing and build status. Without it: Writes the listing from your description and lists what to check by hand.
- **Google Play Console**: Uses your current Play listing and reports. Without it: Asks you to paste the current listing, if you have one.
- **GitHub**: Checks the app's real version and permissions in the code. Without it: Asks you about permissions and version.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: store-listing.md, screenshot-plan.md and launch-checklist.md all exist in the output folder and are non-empty. Check it by: ls -l the output folder; each of the three files must have size above 0.
- `listing-char-counts`: store-listing.md shows a character count for every field of each chosen store (Apple: title, subtitle, keywords, description; Google Play: title, short description, description; both if platforms was skipped), and each count equals the real length. Check it by: Open store-listing.md and run len() in python3 on the text of every field each chosen store needs; a missing field fails; compare each with the stated count.
- `no-unmarked-store-limits`: Every store limit, fee, uniqueness rule or review time stated in any of the three files is marked [to confirm] or sits in the single top note 'Store limits from general knowledge; check the store [to confirm]'. Check it by: Read all three files and search with grep -n -i -w -E 'limit|limits|fee|fees|review time|unique|maximum|characters'. Only a hit that states a store rule needs [to confirm] or must be the top note. Character counts of the listing's own text and the app's own features are not hits.
- `no-invented-claims`: Every feature, speed or quality claim in the listing, captions and idea lines appears in the user's app_brief, screens, real_proof or a later answer they gave when asked (extra features, confirmed screens or notification); none of fast, seconds, easy, instantly, one tap appear unless the user used them. Check it by: grep -n -i -E 'fast|seconds|easy|instantly|one tap|never forget' on the three files, then compare each hit and each claim with the user's inputs and later answers (give the judge both).
- `no-chat-references-or-rival-names`: No saved file mentions the chat (I, me, you did not say, you approved) and none names a rival app the user listed. Hits inside a real_proof quote copied exactly, and 'i.e.', do not count. A rival name counts only when it refers to that product (case-sensitive, not the app's own feature word such as 'streaks'). Check it by: grep -n -i -E '\bI\b|\bme\b|you did not say|you approved|in chat' on the three files; then grep -n -w (without -i) for each rival_apps name. Read each hit and drop those the check says do not count.
- `screenshot-plan-shape`: screenshot-plan.md opens with 'This is a written plan; no images were made', and each planned screen has a caption of 3 to 5 words, a screen to capture and one idea; any unconfirmed screen is [ADD: ...] with no caption. Check it by: Read the first line of screenshot-plan.md; for each screen count caption words with wc -w; grep -c -F '[ADD:' for unconfirmed screens.
- `checklist-verdict-and-ending`: launch-checklist.md has the verdict as its first heading with a date line beneath it, never says 'not ready', and ends with the full folder path, the three files, exactly one next action and at most 3 open items. Check it by: head -5 launch-checklist.md; grep -i 'not ready'; tail -20 launch-checklist.md and count the next-action and open-item lines.

## Try it

> Run the app-store-launch-kit autopilot. My app is: <describe what it does and who it is for>
