# 🌍 skillworld

[![Say what you need done. Your AI gets the best way to do it.](site_src/share.jpg)](https://hitendra1632.github.io/skillworld/)

**World's best skills. Updated every day.**

**One file for everything:** [download skillworld once](https://hitendra1632.github.io/skillworld/get/), add it to your AI and say what you need.
It gets the right job from here and does it with you. In apps that cannot open links it uses the copy inside the download.

**Skills are tools. Autopilots do the job.**

### 👉 [**Pick a job and get it done: the autopilots**](https://hitendra1632.github.io/skillworld/jobs/)

An autopilot is one free pack that runs a whole job in Claude, from rough idea to finished files, using the right skills in the right order. An independent judge then checks the job is really done. Every autopilot has a worked example you can read first. Everything is free, and nothing is tracked.

**Try this first: [Launch a product](https://hitendra1632.github.io/skillworld/autopilots/launch-a-product/).** Say what you are building and get a web page, a Product Hunt listing, posts for X and a 30-second pitch. Copy, paste, answer three questions.

![A scripted example of the launch autopilot](docs/screenshots/launch-kit/demo.gif)

**It picks the model for you.** Each step of an autopilot has a level (fast, standard or deep). In Claude Code, which we tested, steps run on the model that fits, and a step that fails its check is retried once on a stronger one. You are never asked to choose. In every other app it runs on the model you're already using. [How it works](docs/MODELS.md).

**Watch it work.** While an autopilot runs you can see each step, what it is doing now and the final check, on your own computer. [See a sample](https://hitendra1632.github.io/skillworld/watch/).

## How autopilots work

1. **Pick one.** Choose the job on the [website](https://hitendra1632.github.io/skillworld/jobs/), add the autopilot once, and start it with one line, for example `/autopilot launch-a-product`.
2. **It asks what you can connect (optional), so it uses your real data.** Say skip and it works from what you paste or attach.
3. **It runs, and a judge checks it.** Claude runs the skills in order and saves your files. Then a separate judge tests every "done when" check with evidence from the files. Anything that fails is rerun (up to two times), and you are asked: "Is this what you wanted?"
4. **Failures make it better.** If a job still fails, you can choose to send a short report with nothing private in it (`SKILLWORLD_ISSUES=never` turns this off). When three or more people hit the same failure, a draft fix is proposed, and the owner reviews and merges every change.

**And then it becomes yours.** With [Native skills](INSTALL.md#make-your-skills-native), it learns your way of working on your own computer and rewrites your installed skills and autopilots to fit. You approve every change, and one command undoes it.

## Autopilots

Each one shows the skills it uses, what you get, and how many reported runs worked. Only runs people report are counted; nothing is collected silently.

<!-- BEGIN autopilots -->
### Start and validate

Test an idea before you spend time building it.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Introduce a candidate to a client](https://hitendra1632.github.io/skillworld/autopilots/candidate-pack/) | freelancer | Turn a CV and your notes into a fair one-page summary for your client, with every fact traced and the candidate's own yes on record. | doc-coauthoring, xlsx, docx, copywriting | `/autopilot candidate-pack` | No reports yet |
| [Competitor teardown](https://hitendra1632.github.io/skillworld/autopilots/competitor-teardown/) | founder | Study 2 to 4 competitors, see where you win and lose, find your open space and get a one-page cheat sheet (battlecard) for sales conversations. | competitor-profiling, competitive-intel, competitive-landscape, sales-enablement | `/autopilot competitor-teardown` | No reports yet |
| [Customer interview kit](https://hitendra1632.github.io/skillworld/autopilots/customer-interview-kit/) | founder | Get everything you need to talk to customers: a call script, an invite message, a notes sheet and a written backup questionnaire. | customer-research, copywriting, product-manager-toolkit, to-questionnaire | `/autopilot customer-interview-kit` | No reports yet |
| [Build a starter financial model](https://hitendra1632.github.io/skillworld/autopilots/financial-model-starter/) | legal-finance | Turn what you know about your business into assumptions, three 12-month cases, key numbers and a workbook, as a draft for your accountant to review. | startup-financial-modeling, startup-metrics-framework, xlsx | `/autopilot financial-model-starter` | No reports yet |
| [Hire someone without guessing](https://hitendra1632.github.io/skillworld/autopilots/hire-someone/) | founder | Turn what you need done into a role sheet, a job post, fair screening notes, an interview kit and candidate messages. | doc-coauthoring, copywriting, job-description-analyzer, interview-prep-generator, xlsx | `/autopilot hire-someone` | No reports yet |
| [Get a new hire through their first 30 days](https://hitendra1632.github.io/skillworld/autopilots/new-hire-onboarding/) | founder | Turn a role into a first-30-days plan, a checklist, a welcome message and an FAQ, then see what to do each week. | interview-me, planning-and-task-breakdown, xlsx, copywriting, doc-coauthoring, copy-editing | `/autopilot new-hire-onboarding` | No reports yet |
| [Turn a rough idea into a product requirements doc](https://hitendra1632.github.io/skillworld/autopilots/prd-from-rough-idea/) | pm | Start from a half-formed idea and end with a clear one-page brief, a short requirements doc, user stories and a ranked feature list. | interview-me, product-manager-toolkit, to-spec | `/autopilot prd-from-rough-idea` | No reports yet |
| [Plan the next three months](https://hitendra1632.github.io/skillworld/autopilots/quarter-plan/) | founder | Turn a pile of goals into at most three priorities, each with a number, an owner and a date, and a list of what to stop. | ceo-advisor, doc-coauthoring, planning-and-task-breakdown, copywriting | `/autopilot quarter-plan` | No reports yet |
| [Lay out the facts on each candidate](https://hitendra1632.github.io/skillworld/autopilots/shortlist-candidates/) | founder | See, for every must-have, what each CV really says, with the exact line, so you can decide fairly. | job-description-analyzer, doc-coauthoring, xlsx | `/autopilot shortlist-candidates` | No reports yet |
| [Validate an idea](https://hitendra1632.github.io/skillworld/autopilots/validate-an-idea/) | founder | Find out whether an idea is worth building: demand, competitors, pricing and risks. | interview-me, before-you-build, competitive-landscape, pricing, doc-coauthoring | `/autopilot validate-an-idea` | No reports yet |
| [Write down how a job is done so someone else can do it](https://hitendra1632.github.io/skillworld/autopilots/write-down-a-process/) | founder | Talk through a job you do from memory and get a step-by-step guide, a one-page checklist, a what-if sheet and a test to prove it works. | doc-coauthoring, planning-and-task-breakdown | `/autopilot write-down-a-process` | No reports yet |

### Launch and sell

Get a product out and win your first customers.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Answer a tender or RFP without missing a requirement](https://hitendra1632.github.io/skillworld/autopilots/answer-a-tender/) | sales | Turn a long tender document into a requirement list, an honest bid or no-bid decision, a drafted response, a price sheet and a final check. | xlsx, doc-coauthoring, copy-editing | `/autopilot answer-a-tender` | No reports yet |
| [Answer new enquiries before they go cold](https://hitendra1632.github.io/skillworld/autopilots/answer-new-leads/) | sales | Turn pasted enquiries into a scored lead list, reply drafts, a follow-up plan and a tracker. | product-marketing, xlsx, prospecting, copywriting, sales-enablement, doc-coauthoring | `/autopilot answer-new-leads` | No reports yet |
| [App store launch kit](https://hitendra1632.github.io/skillworld/autopilots/app-store-launch-kit/) | developer | Get your store listing text, a screenshot plan with captions and a launch-day checklist for your mobile app. | app-store-optimization, app-store-screenshots, launch | `/autopilot app-store-launch-kit` | No reports yet |
| [Case study from a customer call](https://hitendra1632.github.io/skillworld/autopilots/case-study-from-transcript/) | marketer | Turn a recorded or typed customer conversation into a case study that uses their real words, plus a social post, with a checklist for getting their approval. | customer-research, copywriting, copy-editing, social | `/autopilot case-study-from-transcript` | No reports yet |
| [Get paid for overdue invoices](https://hitendra1632.github.io/skillworld/autopilots/chase-unpaid-invoices/) | freelancer | Turn a list of unpaid invoices into a clear overdue sheet, polite reminders, a follow-up plan and a tracker. | xlsx, churn-prevention, copywriting, sales-enablement, doc-coauthoring | `/autopilot chase-unpaid-invoices` | No reports yet |
| [Welcome a new client](https://hitendra1632.github.io/skillworld/autopilots/client-onboarding-pack/) | freelancer | Turn a signed deal into a welcome message, the questions still open, an access list and a plan for the first 30 days. | doc-coauthoring, to-questionnaire, planning-and-task-breakdown, copywriting | `/autopilot client-onboarding-pack` | No reports yet |
| [Cold outreach kit](https://hitendra1632.github.io/skillworld/autopilots/cold-outreach-kit/) | sales | Write the messages that start sales conversations: a clear picture of your buyer, a reason to reply, a 4-email sequence and a call script with answers to common pushback. | customer-research, offers, copywriting, sales-enablement | `/autopilot cold-outreach-kit` | No reports yet |
| [Run the front desk today](https://hitendra1632.github.io/skillworld/autopilots/front-desk-day/) | anyone | Sort booking messages, keep the diary free of double bookings, offer free times to the waiting list and get replies ready to send. | customer-research, xlsx, copywriting, doc-coauthoring | `/autopilot front-desk-day` | No reports yet |
| [Investor update](https://hitendra1632.github.io/skillworld/autopilots/investor-update/) | founder | Turn your monthly numbers into a clear update with a metrics sheet and a PDF. | startup-metrics-framework, xlsx, doc-coauthoring, pdf | `/autopilot investor-update` | No reports yet |
| [Get ready for the job](https://hitendra1632.github.io/skillworld/autopilots/job-day-pack/) | freelancer | Turn an agreed quote into a job sheet, a parts list, messages to the customer and a sign-off sheet for the day. | doc-coauthoring, xlsx, planning-and-task-breakdown, copywriting, docx | `/autopilot job-day-pack` | No reports yet |
| [Launch a product](https://hitendra1632.github.io/skillworld/autopilots/launch-a-product/) | founder | Paste what you are building. Get a web page, a Product Hunt listing, posts for X and a short pitch, ready to check and publish. | product-marketing, copywriting, frontend-design, launch, social, copy-editing | `/autopilot launch-a-product` | No reports yet |
| [Launch video for your project](https://hitendra1632.github.io/skillworld/autopilots/launch-video/) | developer | Turn your project's own code or website into a 30 to 60 second 1080p launch video with captions, music and post-ready share text, using only what the project really says. | brag, ffmpeg-skill | `/autopilot launch-video` | No reports yet |
| [Handle orders and returns](https://hitendra1632.github.io/skillworld/autopilots/orders-and-returns-desk/) | founder | Sort order questions and return requests, check each one against your own policy, and get a reply drafted for every message. | doc-coauthoring, pandas-pro, xlsx, copywriting | `/autopilot orders-and-returns-desk` | No reports yet |
| [Build a pricing page from scratch](https://hitendra1632.github.io/skillworld/autopilots/pricing-page/) | founder | Choose your plans and prices, add a guarantee, write the pricing page and plan a simple price test. | pricing, offers, copywriting, ab-testing | `/autopilot pricing-page` | No reports yet |
| [Product demo video from your real pages](https://hitendra1632.github.io/skillworld/autopilots/product-demo-video/) | developer | Turn a web page or web app you built into a silent product demo video where every shot is a real capture of your own pages, cut to the length you ask for. | video-shotcraft, ffmpeg-skill, stageshow | `/autopilot product-demo-video` | No reports yet |
| [List a product for sale online](https://hitendra1632.github.io/skillworld/autopilots/product-listing-pack/) | marketer | Turn plain product facts into shop listings, a photo plan, search words and launch posts you can paste in yourself. | product-marketing, content-strategy, copywriting, image, social, copy-editing, doc-coauthoring | `/autopilot product-listing-pack` | No reports yet |
| [See where every project stands](https://hitendra1632.github.io/skillworld/autopilots/project-status-desk/) | freelancer | See which client projects are late, who is waiting for whom, and get an honest update ready for each client. | planning-and-task-breakdown, xlsx, doc-coauthoring, copywriting | `/autopilot project-status-desk` | No reports yet |
| [Prospect list to first meetings](https://hitendra1632.github.io/skillworld/autopilots/prospect-list-to-first-meetings/) | sales | Build a small list of likely buyers from public sources, with talking points, personal email drafts and a meeting plan. | prospecting, sales-enablement, copywriting | `/autopilot prospect-list-to-first-meetings` | No reports yet |
| [Quote a job and follow it up](https://hitendra1632.github.io/skillworld/autopilots/quote-a-job/) | freelancer | Turn a customer's request and your own prices into a clear written quote: what is included, what is not, a total that adds up, and messages to follow up. | doc-coauthoring, xlsx, copywriting, docx | `/autopilot quote-a-job` | No reports yet |
| [Get a repair sorted](https://hitendra1632.github.io/skillworld/autopilots/repair-request-to-fix/) | founder | Sort repair requests by how urgent they are, get messages ready for contractors and tenants, and keep every open repair moving. | planning-and-task-breakdown, xlsx, copywriting | `/autopilot repair-request-to-fix` | No reports yet |
| [Privacy policy draft for your site or app](https://hitendra1632.github.io/skillworld/autopilots/website-legal-pages/) | founder | Get a privacy policy draft built only from what your product really collects, a plain-language summary and a checklist for a lawyer. | doc-coauthoring, privacy-policy, copy-editing | `/autopilot website-legal-pages` | No reports yet |
| [Win a client](https://hitendra1632.github.io/skillworld/autopilots/win-a-client/) | freelancer | Understand the client, set a price, shape the offer and write a proposal and NDA draft. | customer-research, offers, pricing, doc-coauthoring, docx, draft-nda | `/autopilot win-a-client` | No reports yet |

### Market and grow

Be found, post steadily and keep people coming back.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Ad creative set](https://hitendra1632.github.io/skillworld/autopilots/ad-creative-set/) | marketer | Get five different ad ideas (each one a different reason to buy, built from what your customers said), with headlines, text that fits each platform, and a brief for each picture. | product-marketing, customer-research, ad-creative, image, copy-editing | `/autopilot ad-creative-set` | No reports yet |
| [Audit my ads](https://hitendra1632.github.io/skillworld/autopilots/audit-my-ads/) | marketer | Upload an export from your ad account and see where the money goes, what is being wasted, and what to fix first. | pandas-pro, ads, attribution, ad-creative, docx | `/autopilot audit-my-ads` | No reports yet |
| [Content week](https://hitendra1632.github.io/skillworld/autopilots/content-week/) | marketer | A week of content from one topic: plan, article, social posts, newsletter and image ideas. | content-strategy, seo-content-brief, doc-coauthoring, humanizer, social, copywriting, image | `/autopilot content-week` | No reports yet |
| [Clear your customer support inbox](https://hitendra1632.github.io/skillworld/autopilots/customer-support-desk/) | founder | Paste your customer messages and get them sorted by urgency, replies drafted, a help page and a list of what needs you. | customer-research, incident-runbook-templates, copywriting, humanizer, doc-coauthoring | `/autopilot customer-support-desk` | No reports yet |
| [Stop losing money to no-shows and late cancellations](https://hitendra1632.github.io/skillworld/autopilots/cut-no-shows/) | freelancer | Get fair booking rules, reminder messages, a way to fill empty slots and a simple sheet to see whether no-shows drop. | xlsx, doc-coauthoring, copywriting | `/autopilot cut-no-shows` | No reports yet |
| [Fix the gap between sign-up and first use](https://hitendra1632.github.io/skillworld/autopilots/fix-signup-to-first-use/) | founder | See where new users drop off, get a better first-use flow, a short win-back message sequence and a simple test plan. | analytics, onboarding, churn-prevention, ab-testing | `/autopilot fix-signup-to-first-use` | No reports yet |
| [Get your local business found on the map](https://hitendra1632.github.io/skillworld/autopilots/get-found-locally/) | founder | Turn a few facts about your shop or service into map profile text, a review request, a month of posts and a checklist you can follow. | product-marketing, copywriting, social, copy-editing, doc-coauthoring | `/autopilot get-found-locally` | No reports yet |
| [Free download and signup page](https://hitendra1632.github.io/skillworld/autopilots/lead-magnet-and-signup-page/) | marketer | No email list yet? Get a free-download idea matched to your buyer, its outline, signup page words, a gentle popup and three posts to promote it. | lead-magnets, copywriting, popups, social | `/autopilot lead-magnet-and-signup-page` | No reports yet |
| [Make a 90-day marketing plan you can actually keep](https://hitendra1632.github.io/skillworld/autopilots/marketing-plan-90-days/) | founder | Get a short positioning note, two or three channels that fit your time and money, a week-by-week calendar, first drafts and a scoreboard. | product-marketing, marketing-plan, content-strategy, copywriting, xlsx, doc-coauthoring | `/autopilot marketing-plan-90-days` | No reports yet |
| [Turn customer reviews into replies and fixes](https://hitendra1632.github.io/skillworld/autopilots/reviews-to-fixes/) | marketer | Paste your reviews and get the main themes, reply drafts, an ordered fix list and marketing lines your customers' words support. | customer-research, copywriting, product-manager-toolkit, copy-editing, doc-coauthoring | `/autopilot reviews-to-fixes` | No reports yet |
| [SEO article from a keyword](https://hitendra1632.github.io/skillworld/autopilots/seo-article-from-keyword/) | marketer | Turn one search phrase and your own real experience into a brief, a finished article and the hidden page data that search engines read. | seo-content-brief, copywriting, copy-editing, seo-schema | `/autopilot seo-article-from-keyword` | No reports yet |
| [SEO site audit](https://hitendra1632.github.io/skillworld/autopilots/seo-site-audit/) | marketer | Find why a site is not ranking and get a prioritised fix list. | seo-audit, seo-technical, seo-content-brief, schema, seo-sitemap | `/autopilot seo-site-audit` | No reports yet |
| [Show up in AI answers](https://hitendra1632.github.io/skillworld/autopilots/show-up-in-ai-answers/) | marketer | See who AI assistants name when customers ask about what you sell, find what holds your pages back, and get three rewritten pages and a plan to check again. | ai-seo, seo-geo, copywriting, schema | `/autopilot show-up-in-ai-answers` | No reports yet |
| [Win back churned customers](https://hitendra1632.github.io/skillworld/autopilots/win-back-churned-customers/) | founder | Find who cancelled, group them by why, and write one win-back email draft for each group. | analytics, churn-prevention, offers, copywriting | `/autopilot win-back-churned-customers` | No reports yet |
| [Work with creators without wasting your budget](https://hitendra1632.github.io/skillworld/autopilots/work-with-creators/) | marketer | Choose the kind of creator deal, check a shortlist, write personal messages, a brief with disclosure rules and a tracker to see what paid off. | influencer-marketing, copywriting, xlsx, doc-coauthoring | `/autopilot work-with-creators` | No reports yet |

### Get hired

CVs, interviews and the offer.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Ask for a raise with proof and a plan](https://hitendra1632.github.io/skillworld/autopilots/ask-for-a-raise/) | everyday | Turn what you have done into proof, compare your pay with real sources, choose a number, and get a one-page case, messages and notes for the talk. | xlsx, doc-coauthoring, copywriting, negotiation | `/autopilot ask-for-a-raise` | No reports yet |
| [Choose between two job offers](https://hitendra1632.github.io/skillworld/autopilots/choose-between-job-offers/) | jobseeker | Work out what matters to you, compare the offers fairly, get a hard second opinion and leave with a one-page decision. | interview-me, offer-comparison-analyzer, idea-refine, docx | `/autopilot choose-between-job-offers` | No reports yet |
| [Find a job and apply without getting lost](https://hitendra1632.github.io/skillworld/autopilots/find-a-job/) | jobseeker | Decide what to look for, search the right job sites, weed out bad posts, reach people, and get a weekly plan that tells you what to do next. | job-search-brief, linkedin-search-plan, job-research, job-check, linkedin-profile-optimizer, cold-email-writer, xlsx, interview-prep-generator, doc-coauthoring | `/autopilot find-a-job` | No reports yet |
| [Turn a resume bullet into a portfolio case study](https://hitendra1632.github.io/skillworld/autopilots/portfolio-case-study/) | jobseeker | Expand one line from your resume into a full project story, make it sound like you, and plan where it sits on your portfolio page. | portfolio-case-study-writer, humanizer, interactive-portfolio | `/autopilot portfolio-case-study` | No reports yet |
| [Tailor your resume and cover letter to one job](https://hitendra1632.github.io/skillworld/autopilots/tailor-my-application/) | jobseeker | Match one job post to your real experience, see the gaps plainly, and get a tailored resume and cover letter where every claim traces back to what you told it. | job-description-analyzer, resume-tailor, cover-letter-generator | `/autopilot tailor-my-application` | No reports yet |
| [Write your self-review and prepare for the talk](https://hitendra1632.github.io/skillworld/autopilots/write-my-self-review/) | everyday | Turn a year of scattered notes into proven results, a self-review in your own voice, goals for next year and notes for the talk with your manager. | xlsx, doc-coauthoring, humanizer, planning-and-task-breakdown | `/autopilot write-my-self-review` | No reports yet |

### Work with data

Turn spreadsheets and notes into clear reports.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Read the results of an A/B test](https://hitendra1632.github.io/skillworld/autopilots/ab-test-readout/) | marketer | Turn the numbers from a finished A/B test into a fair verdict, the caveats, and a one-page readout your team can act on. | pandas-pro, ab-testing, doc-coauthoring | `/autopilot ab-test-readout` | No reports yet |
| [Tell the client what happened](https://hitendra1632.github.io/skillworld/autopilots/client-results-report/) | marketer | Turn your exports into a monthly client report in plain words, where every number can be traced to its source. | pandas-pro, analytics, doc-coauthoring, pptx | `/autopilot client-results-report` | No reports yet |
| [Data to board deck](https://hitendra1632.github.io/skillworld/autopilots/data-to-board-deck/) | analyst | Clean a spreadsheet, find what it says and turn it into a themed slide deck. | xlsx, pandas-pro, theme-factory, pptx | `/autopilot data-to-board-deck` | No reports yet |
| [Turn a messy spreadsheet into a clear report](https://hitendra1632.github.io/skillworld/autopilots/messy-spreadsheet-to-report/) | anyone | Find what is wrong in a messy spreadsheet, clean it with your approval, and get a summary workbook and a short report that answers your question. | pandas-pro, xlsx, doc-coauthoring | `/autopilot messy-spreadsheet-to-report` | No reports yet |
| [Make sense of your user research](https://hitendra1632.github.io/skillworld/autopilots/user-research-synthesis/) | pm | Turn a pile of interview notes into clear themes, a ranked list of opportunities and a short readout for your team. | customer-research, product-manager-toolkit, doc-coauthoring | `/autopilot user-research-synthesis` | No reports yet |
| [Turn weekly numbers into a one-page report](https://hitendra1632.github.io/skillworld/autopilots/weekly-business-report/) | analyst | Paste or attach your weekly numbers and get a one-page digest that shows what changed, what looks odd and what to do next. | pandas-pro, analytics, doc-coauthoring | `/autopilot weekly-business-report` | No reports yet |

### Write and publish

Draft, polish and send out writing that sounds like you.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Plan AI video clips without wasting credits](https://hitendra1632.github.io/skillworld/autopilots/ai-video-shot-plan/) | creator | Before you spend credits in an AI video generator, get a shot list, a prompt for each shot, a spending cap, a one-shot test and an edit plan. | video, copywriting | `/autopilot ai-video-shot-plan` | No reports yet |
| [Edit a talking-head video for YouTube and vertical platforms](https://hitendra1632.github.io/skillworld/autopilots/edit-talking-head-video/) | developer | Cut the silences and fillers from one talking-head recording, add captions that match the words, set loudness to about -14 LUFS and export a YouTube file and a vertical file. | video-use, ffmpeg-skill | `/autopilot edit-talking-head-video` | No reports yet |
| [Idea to finished explainer video](https://hitendra1632.github.io/skillworld/autopilots/idea-to-explainer-video/) | creator | Start with a topic and your own take, and finish with a narrated-style explainer video drawn in code (or a playable preview if tools are missing), with sources, captions and upload text. | content-strategy, copywriting, video, javascript-animation, social | `/autopilot idea-to-explainer-video` | No reports yet |
| [Idea to vertical short video](https://hitendra1632.github.io/skillworld/autopilots/idea-to-short-video/) | creator | Start with one idea and finish with a 20 to 60 second vertical video drawn in code (or a playable preview if tools are missing), captions, and upload text. | content-strategy, copywriting, video, javascript-animation, social | `/autopilot idea-to-short-video` | No reports yet |
| [Turn a long video into 3 to 5 vertical shorts](https://hitendra1632.github.io/skillworld/autopilots/long-video-to-shorts/) | developer | From one long talk, interview, podcast or lesson, get 3 to 5 vertical clips under 60 seconds, each opening with a hook in the first 3 seconds, plus a check report and post text. | autoclip, ffmpeg-skill, social | `/autopilot long-video-to-shorts` | No reports yet |
| [Make a documentary](https://hitendra1632.github.io/skillworld/autopilots/make-a-documentary/) | creator | Turn a true story into a 60 to 90 second narrated film, with its sources and photo credits. | content-strategy, cinematic-film, social | `/autopilot make-a-documentary` | No reports yet |
| [Make an animated series from one idea](https://hitendra1632.github.io/skillworld/autopilots/make-an-animated-series/) | creator | Start with one line and get episode 1 of an animated story about a minute long, with a plan that helps keep characters the same and an ending that leads to episode 2. | video, social | `/autopilot make-an-animated-series` | No reports yet |
| [Make writing sound human](https://hitendra1632.github.io/skillworld/autopilots/make-writing-human/) | writer | Scan a draft for machine-sounding patterns, rewrite it, and give it a final edit. | ai-writing-detector, avoid-ai-writing, humanizer, copy-editing | `/autopilot make-writing-human` | No reports yet |
| [Podcast episode kit](https://hitendra1632.github.io/skillworld/autopilots/podcast-episode-kit/) | creator | From an episode transcript, get title options, show notes with chapters, clip picks with captions, and a cover-art brief. | copywriting, social, image, copy-editing | `/autopilot podcast-episode-kit` | No reports yet |
| [Turn one piece into ten](https://hitendra1632.github.io/skillworld/autopilots/repurpose-one-into-ten/) | creator | Take one article, video script or newsletter you already made and get ten ready-to-post pieces for different platforms, with picture briefs. | social, copywriting, image, copy-editing | `/autopilot repurpose-one-into-ten` | No reports yet |
| [Test a camera move in free 3D before you pay for AI video](https://hitendra1632.github.io/skillworld/autopilots/test-my-camera-move/) | developer | Describe a shot and get a simple 3D version you can change for free, then a grey guide video and a prompt to use once in your AI video app. | video, threejs-materials-lighting, webapp-testing | `/autopilot test-my-camera-move` | No reports yet |
| [Translate and localize](https://hitendra1632.github.io/skillworld/autopilots/translate-and-localize/) | everyday | Translate your app, site or document text so it reads naturally, with names, links and fill-in codes left intact. | baoyu-translate, copy-editing, avoid-ai-writing | `/autopilot translate-and-localize` | No reports yet |
| [Turn a talk or video into a blog post and posts](https://hitendra1632.github.io/skillworld/autopilots/video-to-written-content/) | creator | From a recorded talk or video, get a clean transcript, a blog post outline and draft, a short summary and social posts, using only what was said. | transcribe, seo-content-brief, copywriting, social, copy-editing | `/autopilot video-to-written-content` | No reports yet |
| [Write this week's newsletter, with sources](https://hitendra1632.github.io/skillworld/autopilots/weekly-newsletter/) | creator | Give a topic and links, get a sourced newsletter issue, subject lines and short posts to promote it. You send everything yourself. | content-strategy, literature-review, copywriting, copy-editing, social, doc-coauthoring | `/autopilot weekly-newsletter` | No reports yet |

### Study and teach

Research, study guides and lesson plans.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Course outline, feedback form and first lesson](https://hitendra1632.github.io/skillworld/autopilots/course-syllabus-and-slides/) | teacher | Get a course outline from your topic and audience, a lesson-one plan, a short feedback questionnaire and lesson-one slides. | doc-coauthoring, to-questionnaire, pptx | `/autopilot course-syllabus-and-slides` | No reports yet |
| [Research paper](https://hitendra1632.github.io/skillworld/autopilots/research-paper/) | student | Find sources, review the literature, polish your draft, critique it and make talk slides. | paper-lookup, literature-review, research-paper-writing, scholar-evaluation, presenting-conference-talks | `/autopilot research-paper` | No reports yet |
| [Write a scholarship or grant application](https://hitendra1632.github.io/skillworld/autopilots/scholarship-or-grant-application/) | student | Find your real story, draft the essay or statement to the funder's rules, make it sound like you and trim it to the word limit. | interview-me, doc-coauthoring, humanizer, copy-editing | `/autopilot scholarship-or-grant-application` | No reports yet |
| [Study for an exam with a plan that fits your time](https://hitendra1632.github.io/skillworld/autopilots/study-for-an-exam/) | student | Turn an exam date and a topic list into a realistic study plan, short notes from your own material, practice questions with answers and a mistake log. | xlsx, planning-and-task-breakdown, doc-coauthoring | `/autopilot study-for-an-exam` | No reports yet |

### Design and brand

Look like a real company, then critique and fix.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Brand kit](https://hitendra1632.github.io/skillworld/autopilots/brand-kit/) | founder | A voice guide, visual rules, a colour and font theme, a banner design sheet (to build in Canva) and a printable poster. | brand, theme-factory, visual-design-foundations, banner-design, canvas-design | `/autopilot brand-kit` | No reports yet |
| [Design critique and fix list](https://hitendra1632.github.io/skillworld/autopilots/design-critique-fix-list/) | designer | Get an honest review of one screen or page, and an ordered list of fixes with exact sizes, colours and wording that you or a developer can apply. | impeccable, unslop, copywriting, visual-design-foundations | `/autopilot design-critique-fix-list` | No reports yet |
| [Find out how a video was made and plan your own version](https://hitendra1632.github.io/skillworld/autopilots/how-was-this-video-made/) | developer | Give it a video you want to learn from and get a shot list with the technique used in each shot, the sound and on-screen text, and a free-first plan to remake it with your own topic. | ffmpeg-skill, rea-video, copy-editing | `/autopilot how-was-this-video-made` | No reports yet |
| [Landing page from a product description](https://hitendra1632.github.io/skillworld/autopilots/landing-page-from-brief/) | founder | Turn one paragraph about your product into landing page words, a section-by-section layout, a ready-to-open index.html page that works with screen readers and keyboards and has basic search tags, and a short list of things to confirm before you publish. | copywriting, frontend-design, seo-technical | `/autopilot landing-page-from-brief` | No reports yet |
| [Refresh my website](https://hitendra1632.github.io/skillworld/autopilots/refresh-my-website/) | founder | Take the website you already have and get a redesigned version that keeps your words and links but no longer looks like a template. | unslop, hairline-create, impeccable | `/autopilot refresh-my-website` | No reports yet |

### Build software, ship mobile apps

Ship features, fix bugs and understand a codebase. Release, check and grow an app.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Write the docs for your code's public functions](https://hitendra1632.github.io/skillworld/autopilots/api-docs-from-code/) | developer | Read the code, list what each public function really does, and write a reference page with examples that are run wherever that is safe. | api-and-interface-design, documentation-and-adrs, hads | `/autopilot api-docs-from-code` | No reports yet |
| [Architecture diagram pack](https://hitendra1632.github.io/skillworld/autopilots/architecture-diagram-pack/) | developer | Draw a system, a sequence and a data-flow diagram of your code, with every name checked against the repo, and export them as PNGs. | codebase-design, diagram-design | `/autopilot architecture-diagram-pack` | No reports yet |
| [Fix a bug and prove it](https://hitendra1632.github.io/skillworld/autopilots/bug-to-fix-with-tests/) | developer | Find the real cause of a bug, write a test that fails because of it, fix it, and show the tests now pass. | systematic-debugging, test-driven-development, verification-before-completion | `/autopilot bug-to-fix-with-tests` | No reports yet |
| [Incident postmortem, runbook and action list](https://hitendra1632.github.io/skillworld/autopilots/incident-postmortem-kit/) | developer | After an outage or bug, turn the timeline you paste into a blameless postmortem, a runbook for next time and an action-items list. | postmortem-writing, incident-runbook-templates, documentation-and-adrs | `/autopilot incident-postmortem-kit` | No reports yet |
| [Inherit a codebase](https://hitendra1632.github.io/skillworld/autopilots/inherit-a-codebase/) | developer | Map an unfamiliar codebase, list its risks and write an onboarding guide. | documentation-and-adrs, security-audit, codebase-design, doc-coauthoring | `/autopilot inherit-a-codebase` | No reports yet |
| [Build a page that matches a design](https://hitendra1632.github.io/skillworld/autopilots/match-a-design/) | developer | Give it a design you own and get a working page, compared with the original at three screen sizes and fixed until it matches. | webapp-testing, frontend-design | `/autopilot match-a-design` | No reports yet |
| [Mobile app health check](https://hitendra1632.github.io/skillworld/autopilots/mobile-app-health-check/) | developer | Find what is wrong in your mobile app, with file and line for each finding, rank the five fixes that matter most, and fix the ones you pick with tests still passing. | code-review-and-quality, react-native-expert, ui-review, planning-and-task-breakdown, test-driven-development | `/autopilot mobile-app-health-check` | No reports yet |
| [Review a change and clean it up](https://hitendra1632.github.io/skillworld/autopilots/pr-review-and-cleanup/) | developer | Review a code change from several angles, fix what must be fixed, simplify it, and write the pull request description. | code-review-and-quality, code-simplification, pr | `/autopilot pr-review-and-cleanup` | No reports yet |
| [Pre-launch security check](https://hitendra1632.github.io/skillworld/autopilots/pre-launch-security-check/) | developer | Review your own web app's code for common security problems, get a fix list with exact places, and a short pre-launch checklist. | security-audit, secure-code-guardian, security-and-hardening | `/autopilot pre-launch-security-check` | No reports yet |
| [Ship a feature](https://hitendra1632.github.io/skillworld/autopilots/ship-a-feature/) | developer | From a feature request to a spec, plan, tested code, review, PR text and launch checklist. | to-spec, writing-plans, test-driven-development, code-review-and-quality, pr, shipping-and-launch | `/autopilot ship-a-feature` | No reports yet |
| [Ship a mobile release](https://hitendra1632.github.io/skillworld/autopilots/ship-a-mobile-release/) | developer | Release notes from what you actually changed, a build pipeline, store screenshots at the right sizes, a listing within the limits, then build and submit only when you say yes. | git-workflow-and-versioning, eas-workflows, app-store-screenshots, app-store-optimization, eas-app-stores | `/autopilot ship-a-mobile-release` | No reports yet |

### Everyday life

Plans and comparisons for life outside work.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Appeal a health insurance denial](https://hitendra1632.github.io/skillworld/autopilots/appeal-a-health-insurance-denial/) | everyday | Turn a refusal letter into a clear appeal: why they said no, what your plan says, what proof is missing, a note for your doctor and a letter ready to send. | doc-coauthoring, xlsx, copywriting | `/autopilot appeal-a-health-insurance-denial` | No reports yet |
| [Decide on a big purchase](https://hitendra1632.github.io/skillworld/autopilots/big-purchase-decision/) | everyday | Work out what you need, score your options in a spreadsheet and get a tough second opinion before you spend. | interview-me, xlsx, idea-refine | `/autopilot big-purchase-decision` | No reports yet |
| [Find and cancel the subscriptions you are wasting money on](https://hitendra1632.github.io/skillworld/autopilots/cancel-unused-subscriptions/) | everyday | Paste your bank or card lines and get every repeating charge, what it costs a year, what to cancel and how to prove you cancelled. | pdf, xlsx, doc-coauthoring, copywriting | `/autopilot cancel-unused-subscriptions` | No reports yet |
| [Organise care for an older parent](https://hitendra1632.github.io/skillworld/autopilots/care-for-a-parent/) | everyday | Put one clear plan around a parent who needs more help: what they need and want, who does what each week, one page for doctors, the papers to find and how to talk about it. | doc-coauthoring, xlsx, copywriting | `/autopilot care-for-a-parent` | No reports yet |
| [Clear a crowded inbox](https://hitendra1632.github.io/skillworld/autopilots/clear-my-inbox/) | everyday | Paste your emails and get priorities, reply drafts, a to-do list and calendar suggestions. Nothing is sent or added for you. | planning-and-task-breakdown, doc-coauthoring, humanizer, xlsx | `/autopilot clear-my-inbox` | No reports yet |
| [Dispute a wrong charge or get a refund](https://hitendra1632.github.io/skillworld/autopilots/dispute-a-bill/) | everyday | Turn your messy story into a timeline, an evidence list, a clear complaint letter, a call script and a tracker. | doc-coauthoring, xlsx, copywriting, copy-editing, sales-enablement | `/autopilot dispute-a-bill` | No reports yet |
| [Make a home insurance claim and check the offer](https://hitendra1632.github.io/skillworld/autopilots/home-insurance-claim/) | everyday | After a leak, fire, storm or theft, get your facts in order: what your policy says, a list of what was lost, the proof, a clear claim and a way to check the offer. | doc-coauthoring, xlsx, copywriting | `/autopilot home-insurance-claim` | No reports yet |
| [Make a household budget you can keep](https://hitendra1632.github.io/skillworld/autopilots/household-budget/) | everyday | Sort your spending, set a monthly budget that adds up, plan one debt or saving goal and see when bills leave. | doc-coauthoring, xlsx, planning-and-task-breakdown | `/autopilot household-budget` | No reports yet |
| [Keep my skills native](https://hitendra1632.github.io/skillworld/autopilots/keep-my-skills-native/) | everyday | Keep your tailored skills up to date and fitted to how you work, on your own computer. | documentation-and-adrs, writing-skills, skill-creator, doc-coauthoring | `/autopilot keep-my-skills-native` | No reports yet |
| [Move home without forgetting anything](https://hitendra1632.github.io/skillworld/autopilots/move-home/) | everyday | Get a dated moving plan, a list of who needs your new address, a fair way to compare movers, a packing plan, a budget and messages ready to send. | doc-coauthoring, planning-and-task-breakdown, xlsx, copywriting | `/autopilot move-home` | No reports yet |
| [Plan a trip without forgetting anything](https://hitendra1632.github.io/skillworld/autopilots/plan-a-trip/) | everyday | Get travel and area options, a day-by-day plan, a trip budget, a booking checklist and a packing list. | doc-coauthoring, planning-and-task-breakdown, xlsx | `/autopilot plan-a-trip` | No reports yet |
| [Plan an event without forgetting anything](https://hitendra1632.github.io/skillworld/autopilots/plan-an-event/) | anyone | Get a plan with deadlines, a budget sheet, a guest list, invitation messages, a timed schedule for the day and a backup plan. | doc-coauthoring, planning-and-task-breakdown, xlsx, copywriting | `/autopilot plan-an-event` | No reports yet |
| [Turn an overwhelming to-do list into a calm week](https://hitendra1632.github.io/skillworld/autopilots/plan-my-week/) | everyday | Break a big to-do list into small steps, get a realistic one-week plan with an easy first task each day, and a gentle plan for a bad day. | interview-me, planning-and-task-breakdown, i-have-adhd | `/autopilot plan-my-week` | No reports yet |
| [Plan a week of meals and one shopping list](https://hitendra1632.github.io/skillworld/autopilots/plan-weekly-meals/) | everyday | Get dinners that fit your people and your time, an ingredient check against food rules, one shopping list and a prep plan. | doc-coauthoring, planning-and-task-breakdown, xlsx | `/autopilot plan-weekly-meals` | No reports yet |
| [Turn meetings into actions](https://hitendra1632.github.io/skillworld/autopilots/turn-meetings-into-actions/) | pm | From a recording or transcript, get who does what by when, each tied to the words that were said. | transcribe, planning-and-task-breakdown, doc-coauthoring | `/autopilot turn-meetings-into-actions` | No reports yet |

### Run in production

Deploy, speed up, secure and cut costs.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Cut my cloud bill](https://hitendra1632.github.io/skillworld/autopilots/cut-my-cloud-bill/) | developer | A list of savings in dollars per month worked out from your own usage, with each change as a diff you can review. Nothing is applied. | cost-optimization, terraform-engineer, kubernetes-patterns, verification-before-completion | `/autopilot cut-my-cloud-bill` | No reports yet |
| [Deploy my app](https://hitendra1632.github.io/skillworld/autopilots/deploy-my-app/) | developer | Set up hosting, a test-and-deploy pipeline, a health check, logs and a rollback you have tried, without putting any secret in a file. | setup-deploy, ci-cd-and-automation, observability-and-instrumentation, shipping-and-launch, canary | `/autopilot deploy-my-app` | No reports yet |
| [Make slow queries fast](https://hitendra1632.github.io/skillworld/autopilots/make-slow-queries-fast/) | developer | See why each query is slow, get a faster version that returns the same results, and an index migration you apply yourself. | sql-optimization-patterns, sql-pro | `/autopilot make-slow-queries-fast` | No reports yet |
| [Security compliance starter](https://hitendra1632.github.io/skillworld/autopilots/security-compliance-starter/) | developer | See where your app and setup fall short of ISO 27001 or SOC 2, with evidence for each gap and a 30-day plan. | security-audit, information-security-manager-iso27001, security-and-hardening | `/autopilot security-compliance-starter` | No reports yet |

### Data and ML

Clean data, search your documents and train small models.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Build an AI agent](https://hitendra1632.github.io/skillworld/autopilots/build-an-ai-agent/) | developer | Build a small AI agent that does one real task with tools, knows when to stop, and asks before it changes anything. | agent-designer, eval-harness-first, mcp-builder, prompt-engineering-patterns | `/autopilot build-an-ai-agent` | No reports yet |
| [Chatbot over my docs](https://hitendra1632.github.io/skillworld/autopilots/chatbot-over-my-docs/) | developer | Build a chatbot that runs on your computer, answers from your documents with sources, and comes with a test that says how often it is right. | rag-architect, eval-harness-first, prompt-engineering-patterns | `/autopilot chatbot-over-my-docs` | No reports yet |
| [Clean a messy dataset](https://hitendra1632.github.io/skillworld/autopilots/clean-a-messy-dataset/) | developer | Agree the quality rules, clean a copy of your data, and get a log of every change plus a pass or fail report. | data-quality-frameworks, pandas-pro, dataset-curation | `/autopilot clean-a-messy-dataset` | No reports yet |
| [Cut my AI bill](https://hitendra1632.github.io/skillworld/autopilots/cut-my-ai-bill/) | developer | See where your AI spending goes and get changes that cut it without making answers worse. | cost-optimization, eval-harness-first, prompt-caching-strategy, context-engineering | `/autopilot cut-my-ai-bill` | No reports yet |
| [Fine-tune a small model](https://hitendra1632.github.io/skillworld/autopilots/fine-tune-a-small-model/) | developer | Check that training is the right fix, prepare clean data and a fair test, then compare the model before and after. | finetuning-method-selection, eval-harness-first, dataset-curation, lora-qlora-recipes | `/autopilot fine-tune-a-small-model` | No reports yet |
| [Guard my AI agent](https://hitendra1632.github.io/skillworld/autopilots/guard-my-ai-agent/) | developer | Test your own AI agent for the common ways it can be tricked, then add guards and test again. | ai-security, security-and-hardening, secure-code-guardian | `/autopilot guard-my-ai-agent` | No reports yet |
| [Test my AI app](https://hitendra1632.github.io/skillworld/autopilots/test-my-ai-app/) | developer | Find out how often your AI app is right, and get a test you can repeat after every change. | evaluation-methodology, eval-harness-first | `/autopilot test-my-ai-app` | No reports yet |

### Specialist fields

Law and money, science and research and build games and robots.

| Autopilot | For | What you get | Skills used | Start line | Reports |
|---|---|---|---|---|---|
| [Check bills before you pay](https://hitendra1632.github.io/skillworld/autopilots/bills-to-approve/) | legal-finance | Check the bills that came in for doubles, changed amounts and new bank details, and get one clear list to say yes or no to. | pdf, xlsx, doc-coauthoring | `/autopilot bills-to-approve` | No reports yet |
| [Browser game prototype](https://hitendra1632.github.io/skillworld/autopilots/browser-game-prototype/) | developer | Turn a game idea into a small playable browser game with a way to win, a way to lose and a speed check. | phaser-core, phaser-arcade-physics, webapp-testing, performance-optimization | `/autopilot browser-game-prototype` | No reports yet |
| [See your cash for 13 weeks](https://hitendra1632.github.io/skillworld/autopilots/cash-forecast/) | legal-finance | See week by week how much money will be in the bank for the next 13 weeks, which week is tightest and what that rests on. | xlsx, startup-financial-modeling, doc-coauthoring | `/autopilot cash-forecast` | No reports yet |
| [Collect documents from clients](https://hitendra1632.github.io/skillworld/autopilots/collect-client-documents/) | legal-finance | See which documents each client still owes you, and get one polite message per person that asks for everything missing at once. | xlsx, copywriting, planning-and-task-breakdown | `/autopilot collect-client-documents` | No reports yet |
| [Never miss a deadline](https://hitendra1632.github.io/skillworld/autopilots/deadline-watch/) | legal-finance | Read your contracts, licences and insurance papers, and get every end date, notice date and filing date on one list, with the page it comes from. | pdf, xlsx, doc-coauthoring | `/autopilot deadline-watch` | No reports yet |
| [Get your papers ready for tax time](https://hitendra1632.github.io/skillworld/autopilots/get-papers-ready-for-tax/) | everyday | Find out which papers you need, which are missing and who has them, put your figures in one sheet, and leave with a clean note for the person who files your taxes. | doc-coauthoring, xlsx, pandas-pro, copywriting | `/autopilot get-papers-ready-for-tax` | No reports yet |
| [Match your bank to your records each month](https://hitendra1632.github.io/skillworld/autopilots/match-bank-to-records/) | freelancer | Paste a month of bank lines and your own list of sales and costs. See what matches, what is missing on either side, and whether the balance adds up. | xlsx, pandas-pro, doc-coauthoring | `/autopilot match-bank-to-records` | No reports yet |
| [Get the month ready to close](https://hitendra1632.github.io/skillworld/autopilots/month-end-close-pack/) | legal-finance | Match the bank to the books, list everything still open, and pack the month for an accountant to review. | pandas-pro, xlsx, doc-coauthoring, copywriting | `/autopilot month-end-close-pack` | No reports yet |
| [NDA starter](https://hitendra1632.github.io/skillworld/autopilots/nda-and-contract-starter/) | legal-finance | Answer a few plain questions and get a Word draft of a confidentiality agreement to take to a lawyer. Not legal advice. | doc-coauthoring, draft-nda, docx | `/autopilot nda-and-contract-starter` | No reports yet |
| [Turn receipts into an expense sheet for your accountant](https://hitendra1632.github.io/skillworld/autopilots/receipts-to-expense-sheet/) | everyday | Paste your receipts and invoices and get a sorted expense sheet, a list of problems to fix, monthly totals and a note for your accountant. | pdf, xlsx, pandas-pro, doc-coauthoring | `/autopilot receipts-to-expense-sheet` | No reports yet |
| [Keep track of rent and leases](https://hitendra1632.github.io/skillworld/autopilots/rent-and-renewals/) | founder | See whose rent has not arrived and which leases end in the next 90 days, with friendly messages ready to send. | xlsx, copywriting, doc-coauthoring | `/autopilot rent-and-renewals` | No reports yet |
| [Literature review](https://hitendra1632.github.io/skillworld/autopilots/review-the-literature/) | researcher | Find real papers on your question, compare them in one table and get a review where every claim points to a source. | paper-lookup, literature-review, scholar-evaluation, research-paper-writing | `/autopilot review-the-literature` | No reports yet |
<!-- END autopilots -->

Install one in Claude Code with `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --autopilot <name>` (e.g. `--autopilot launch-a-product`), then start it with `/autopilot <name>`. In the Claude app, download it from its page on the website. The live list is on the [website](https://hitendra1632.github.io/skillworld/jobs/).

### Paths

Autopilots in order toward a bigger goal. Install a whole path with `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --path <name>` (list them with `--list-paths`).

<!-- BEGIN paths -->
- **Idea to first customer** (about about 125 min): [validate-an-idea](https://hitendra1632.github.io/skillworld/autopilots/validate-an-idea/) → [brand-kit](https://hitendra1632.github.io/skillworld/autopilots/brand-kit/) → [launch-a-product](https://hitendra1632.github.io/skillworld/autopilots/launch-a-product/) → [win-a-client](https://hitendra1632.github.io/skillworld/autopilots/win-a-client/)
- **Know your market** (about about 115 min): [customer-interview-kit](https://hitendra1632.github.io/skillworld/autopilots/customer-interview-kit/) → [competitor-teardown](https://hitendra1632.github.io/skillworld/autopilots/competitor-teardown/) → [pricing-page](https://hitendra1632.github.io/skillworld/autopilots/pricing-page/)
- **Grow an audience** (about about 205 min): [content-week](https://hitendra1632.github.io/skillworld/autopilots/content-week/) → [seo-site-audit](https://hitendra1632.github.io/skillworld/autopilots/seo-site-audit/) → [seo-article-from-keyword](https://hitendra1632.github.io/skillworld/autopilots/seo-article-from-keyword/) → [show-up-in-ai-answers](https://hitendra1632.github.io/skillworld/autopilots/show-up-in-ai-answers/) → [repurpose-one-into-ten](https://hitendra1632.github.io/skillworld/autopilots/repurpose-one-into-ten/)
- **Land your first clients** (about about 120 min): [cold-outreach-kit](https://hitendra1632.github.io/skillworld/autopilots/cold-outreach-kit/) → [win-a-client](https://hitendra1632.github.io/skillworld/autopilots/win-a-client/) → [case-study-from-transcript](https://hitendra1632.github.io/skillworld/autopilots/case-study-from-transcript/)
- **New codebase to first pull request** (about about 165 min): [inherit-a-codebase](https://hitendra1632.github.io/skillworld/autopilots/inherit-a-codebase/) → [bug-to-fix-with-tests](https://hitendra1632.github.io/skillworld/autopilots/bug-to-fix-with-tests/) → [pr-review-and-cleanup](https://hitendra1632.github.io/skillworld/autopilots/pr-review-and-cleanup/) → [ship-a-feature](https://hitendra1632.github.io/skillworld/autopilots/ship-a-feature/)
- **Data to decision** (about about 95 min): [messy-spreadsheet-to-report](https://hitendra1632.github.io/skillworld/autopilots/messy-spreadsheet-to-report/) → [ab-test-readout](https://hitendra1632.github.io/skillworld/autopilots/ab-test-readout/) → [data-to-board-deck](https://hitendra1632.github.io/skillworld/autopilots/data-to-board-deck/)
- **Research to roadmap** (about about 180 min): [customer-interview-kit](https://hitendra1632.github.io/skillworld/autopilots/customer-interview-kit/) → [user-research-synthesis](https://hitendra1632.github.io/skillworld/autopilots/user-research-synthesis/) → [prd-from-rough-idea](https://hitendra1632.github.io/skillworld/autopilots/prd-from-rough-idea/) → [ship-a-feature](https://hitendra1632.github.io/skillworld/autopilots/ship-a-feature/)
- **Get the offer** (about about 145 min): [find-a-job](https://hitendra1632.github.io/skillworld/autopilots/find-a-job/) → [portfolio-case-study](https://hitendra1632.github.io/skillworld/autopilots/portfolio-case-study/) → [tailor-my-application](https://hitendra1632.github.io/skillworld/autopilots/tailor-my-application/) → [make-writing-human](https://hitendra1632.github.io/skillworld/autopilots/make-writing-human/) → [choose-between-job-offers](https://hitendra1632.github.io/skillworld/autopilots/choose-between-job-offers/)
- **Launch it on video** (about about 150 min): [launch-a-product](https://hitendra1632.github.io/skillworld/autopilots/launch-a-product/) → [launch-video](https://hitendra1632.github.io/skillworld/autopilots/launch-video/) → [product-demo-video](https://hitendra1632.github.io/skillworld/autopilots/product-demo-video/) → [repurpose-one-into-ten](https://hitendra1632.github.io/skillworld/autopilots/repurpose-one-into-ten/)
- **Get more from a video you recorded** (about about 90 min): [edit-talking-head-video](https://hitendra1632.github.io/skillworld/autopilots/edit-talking-head-video/) → [long-video-to-shorts](https://hitendra1632.github.io/skillworld/autopilots/long-video-to-shorts/) → [video-to-written-content](https://hitendra1632.github.io/skillworld/autopilots/video-to-written-content/)
- **Explain your code** (about about 105 min): [inherit-a-codebase](https://hitendra1632.github.io/skillworld/autopilots/inherit-a-codebase/) → [architecture-diagram-pack](https://hitendra1632.github.io/skillworld/autopilots/architecture-diagram-pack/) → [api-docs-from-code](https://hitendra1632.github.io/skillworld/autopilots/api-docs-from-code/)
- **Learn from a video you admire** (about about 120 min): [how-was-this-video-made](https://hitendra1632.github.io/skillworld/autopilots/how-was-this-video-made/) → [brand-kit](https://hitendra1632.github.io/skillworld/autopilots/brand-kit/) → [launch-video](https://hitendra1632.github.io/skillworld/autopilots/launch-video/)
- **Prototype to production** (about about 215 min): [ship-a-feature](https://hitendra1632.github.io/skillworld/autopilots/ship-a-feature/) → [deploy-my-app](https://hitendra1632.github.io/skillworld/autopilots/deploy-my-app/) → [pre-launch-security-check](https://hitendra1632.github.io/skillworld/autopilots/pre-launch-security-check/) → [security-compliance-starter](https://hitendra1632.github.io/skillworld/autopilots/security-compliance-starter/)
- **Ship a mobile app** (about about 135 min): [mobile-app-health-check](https://hitendra1632.github.io/skillworld/autopilots/mobile-app-health-check/) → [ship-a-mobile-release](https://hitendra1632.github.io/skillworld/autopilots/ship-a-mobile-release/) → [app-store-launch-kit](https://hitendra1632.github.io/skillworld/autopilots/app-store-launch-kit/)
- **Run it well** (about about 145 min): [deploy-my-app](https://hitendra1632.github.io/skillworld/autopilots/deploy-my-app/) → [make-slow-queries-fast](https://hitendra1632.github.io/skillworld/autopilots/make-slow-queries-fast/) → [cut-my-cloud-bill](https://hitendra1632.github.io/skillworld/autopilots/cut-my-cloud-bill/)
- **From messy data to a model** (about about 122 min): [clean-a-messy-dataset](https://hitendra1632.github.io/skillworld/autopilots/clean-a-messy-dataset/) → [chatbot-over-my-docs](https://hitendra1632.github.io/skillworld/autopilots/chatbot-over-my-docs/) → [fine-tune-a-small-model](https://hitendra1632.github.io/skillworld/autopilots/fine-tune-a-small-model/)
- **Research and share** (about about 140 min): [review-the-literature](https://hitendra1632.github.io/skillworld/autopilots/review-the-literature/) → [research-paper](https://hitendra1632.github.io/skillworld/autopilots/research-paper/) → [translate-and-localize](https://hitendra1632.github.io/skillworld/autopilots/translate-and-localize/)
- **Find and keep customers** (about about 175 min): [prospect-list-to-first-meetings](https://hitendra1632.github.io/skillworld/autopilots/prospect-list-to-first-meetings/) → [win-a-client](https://hitendra1632.github.io/skillworld/autopilots/win-a-client/) → [nda-and-contract-starter](https://hitendra1632.github.io/skillworld/autopilots/nda-and-contract-starter/) → [win-back-churned-customers](https://hitendra1632.github.io/skillworld/autopilots/win-back-churned-customers/)
- **Meetings to done** (about about 85 min): [turn-meetings-into-actions](https://hitendra1632.github.io/skillworld/autopilots/turn-meetings-into-actions/) → [prd-from-rough-idea](https://hitendra1632.github.io/skillworld/autopilots/prd-from-rough-idea/) → [plan-my-week](https://hitendra1632.github.io/skillworld/autopilots/plan-my-week/)
- **Build a browser game** (about about 165 min): [prd-from-rough-idea](https://hitendra1632.github.io/skillworld/autopilots/prd-from-rough-idea/) → [browser-game-prototype](https://hitendra1632.github.io/skillworld/autopilots/browser-game-prototype/) → [deploy-my-app](https://hitendra1632.github.io/skillworld/autopilots/deploy-my-app/)
- **From an idea to a video** (about about 290 min): [idea-to-explainer-video](https://hitendra1632.github.io/skillworld/autopilots/idea-to-explainer-video/) → [idea-to-short-video](https://hitendra1632.github.io/skillworld/autopilots/idea-to-short-video/) → [test-my-camera-move](https://hitendra1632.github.io/skillworld/autopilots/test-my-camera-move/) → [ai-video-shot-plan](https://hitendra1632.github.io/skillworld/autopilots/ai-video-shot-plan/) → [make-an-animated-series](https://hitendra1632.github.io/skillworld/autopilots/make-an-animated-series/) → [repurpose-one-into-ten](https://hitendra1632.github.io/skillworld/autopilots/repurpose-one-into-ten/) → [make-a-documentary](https://hitendra1632.github.io/skillworld/autopilots/make-a-documentary/)
- **Make your website pull its weight** (about about 190 min): [design-critique-fix-list](https://hitendra1632.github.io/skillworld/autopilots/design-critique-fix-list/) → [refresh-my-website](https://hitendra1632.github.io/skillworld/autopilots/refresh-my-website/) → [match-a-design](https://hitendra1632.github.io/skillworld/autopilots/match-a-design/) → [audit-my-ads](https://hitendra1632.github.io/skillworld/autopilots/audit-my-ads/)
- **Build an AI app** (about about 465 min): [chatbot-over-my-docs](https://hitendra1632.github.io/skillworld/autopilots/chatbot-over-my-docs/) → [build-an-ai-agent](https://hitendra1632.github.io/skillworld/autopilots/build-an-ai-agent/) → [test-my-ai-app](https://hitendra1632.github.io/skillworld/autopilots/test-my-ai-app/) → [cut-my-ai-bill](https://hitendra1632.github.io/skillworld/autopilots/cut-my-ai-bill/) → [guard-my-ai-agent](https://hitendra1632.github.io/skillworld/autopilots/guard-my-ai-agent/) → [deploy-my-app](https://hitendra1632.github.io/skillworld/autopilots/deploy-my-app/)
<!-- END paths -->

## Workflows

Skill (one ability) → Autopilot (one job) → **Workflow (the whole system).** A workflow runs several autopilots and skills in stages, stops at every decision, saves its progress in a `STATE.md` file so you can come back any day, and never publishes or sends anything for you.

<!-- BEGIN workflows -->
| Workflow | For | What it does | Claude Code |
|---|---|---|---|
| [Build an AI app](https://hitendra1632.github.io/skillworld/workflows/build-an-ai-app/) | developer | Build a chatbot over your documents, give it one task, test it, protect it, put it online and then cut what it costs. | `build-an-ai-app` |
| [Build software, end to end](https://hitendra1632.github.io/skillworld/workflows/build-software-end-to-end/) | developer | Map a codebase, fix a bug with tests, ship a feature, review it, document it and run a security check. | `build-software-end-to-end` |
| [Codebase health programme](https://hitendra1632.github.io/skillworld/workflows/codebase-health/) | developer | Map and audit a codebase, rank the risks, fix them in test-first batches, tighten CI and docs, and report health every month. | `codebase-health` |
| [Content engine](https://hitendra1632.github.io/skillworld/workflows/content-engine/) | marketer | Set up a content machine: strategy and pillars, a search foundation, weekly production with an article, social posts and a newsletter, and a monthly review. | `content-engine` |
| [First ten customers](https://hitendra1632.github.io/skillworld/workflows/first-ten-customers/) | founder | Find your first ten paying customers: who to target, what to offer, outreach messages, call questions, proposals and a weekly pipeline review. | `first-ten-customers` |
| [Freelance launch](https://hitendra1632.github.io/skillworld/workflows/freelance-launch/) | freelancer | Set up a freelance business: a clear profile and portfolio, a brand, your prices and contract basics, and a weekly routine to win clients. | `freelance-launch` |
| [From prototype to production](https://hitendra1632.github.io/skillworld/workflows/from-prototype-to-production/) | developer | Take a working prototype to a tested feature, a live deployment, a security check and, if there is one, a mobile release. | `from-prototype-to-production` |
| [Get my home life in order](https://hitendra1632.github.io/skillworld/workflows/home-life-in-order/) | everyday | Clear the inbox, build a budget that adds up, cancel what you do not use and end with one calm plan for the week. | `home-life-in-order` |
| [Idea to shipped app](https://hitendra1632.github.io/skillworld/workflows/idea-to-shipped-app/) | developer | Take an app idea through spec, architecture, building in tested slices, docs and a release, with a post-release fix pass. | `idea-to-shipped-app` |
| [Land a new job](https://hitendra1632.github.io/skillworld/workflows/land-a-new-job/) | jobseeker | Go from looking for work to choosing an offer: openings, a tailored application, one strong project story and a fair comparison of offers. | `land-a-new-job` |
| [Launch and sell, end to end](https://hitendra1632.github.io/skillworld/workflows/launch-and-sell-end-to-end/) | founder | Take a product from launch plan and pricing through legal drafts, outreach, winning a client and a case study. | `launch-and-sell-end-to-end` |
| [Market and grow, end to end](https://hitendra1632.github.io/skillworld/workflows/market-and-grow-end-to-end/) | marketer | Fix your site's search problems, write an article, reuse it, plan a week of content and build a signup page. | `market-and-grow-end-to-end` |
| [Turn one idea into a month of content](https://hitendra1632.github.io/skillworld/workflows/month-of-content/) | creator | Start with one idea and get a short video, ten posts, up to four finished weeks of content and a weekly newsletter. | `month-of-content` |
| [Raise a seed round](https://hitendra1632.github.io/skillworld/workflows/raise-a-seed-round/) | founder | Prepare to raise: model and metrics, a story, an investor deck, a data room, and monthly investor updates. | `raise-a-seed-round` |
| [From a full phone to a full diary](https://hitendra1632.github.io/skillworld/workflows/run-a-clinic-or-salon/) | founder | Run the front desk of a clinic or salon: be found nearby, sort booking messages, fill gaps, cut missed appointments and read the week. | `run-a-clinic-or-salon` |
| [From a call to a paid job](https://hitendra1632.github.io/skillworld/workflows/run-a-home-services-business/) | founder | Run a plumbing, electrical, cleaning or repair business from being found nearby to answered calls, clear quotes, ready job days and paid bills. | `run-a-home-services-business` |
| [From cold prospect to paid client](https://hitendra1632.github.io/skillworld/workflows/run-a-marketing-agency/) | marketer | Run a marketing agency from the first cold message to a signed client, good work, an honest report, a paid invoice and a case study. | `run-a-marketing-agency` |
| [From a new tenant to a calm month](https://hitendra1632.github.io/skillworld/workflows/run-a-property-business/) | founder | Run a property business: answer people who want a place, get repairs sorted, keep track of rent and leases, and read the month on one page. | `run-a-property-business` |
| [From cold call to a placed candidate](https://hitendra1632.github.io/skillworld/workflows/run-a-recruitment-agency/) | founder | Run a recruitment agency from finding client companies to a signed job, fair facts on each candidate, a clear introduction and a paid fee. | `run-a-recruitment-agency` |
| [From an idea to paying users](https://hitendra1632.github.io/skillworld/workflows/run-a-software-startup/) | founder | Take a software startup from an idea worth building to a launched product, happy users and a monthly investor update. | `run-a-software-startup` |
| [From first talk to a closed month](https://hitendra1632.github.io/skillworld/workflows/run-an-accounting-firm/) | founder | Run an accounting or bookkeeping firm from a new client to collected papers, a month ready for review and fees that get paid. | `run-an-accounting-firm` |
| [From product to repeat orders](https://hitendra1632.github.io/skillworld/workflows/run-an-online-shop/) | founder | Run an online shop from the first listing to ads that pay, answered customers, fair returns and a one-page report every week. | `run-an-online-shop` |
| [Run in production, end to end](https://hitendra1632.github.io/skillworld/workflows/run-in-production-end-to-end/) | developer | Deploy your app, check its security, speed up slow queries and cut your cloud bill, with your yes before changes. | `run-in-production-end-to-end` |
| [Run my whole company](https://hitendra1632.github.io/skillworld/workflows/run-my-company/) | founder | Twenty jobs in six departments, from winning customers to getting paid. Start with the three that hurt most, and begin each day with one page that says what needs your yes. | `run-my-company` |
| [Ship mobile apps, end to end](https://hitendra1632.github.io/skillworld/workflows/ship-mobile-apps-end-to-end/) | developer | Health-check your mobile app, prepare a release and write the store launch kit, with your yes before anything ships. | `ship-mobile-apps-end-to-end` |
| [Start and validate, end to end](https://hitendra1632.github.io/skillworld/workflows/start-and-validate-end-to-end/) | founder | Take a rough idea through requirements, validation, customer interviews, competitors and a first financial model. | `start-and-validate-end-to-end` |
| [Thesis or long paper](https://hitendra1632.github.io/skillworld/workflows/thesis-or-long-paper/) | student | Take a long paper from question to defence: scope, sources, outline, chapter by chapter writing, polish and a presentation. | `thesis-or-long-paper` |
| [Work with data, end to end](https://hitendra1632.github.io/skillworld/workflows/work-with-data-end-to-end/) | analyst | Clean a spreadsheet and report on it, turn it into a board deck and write your monthly investor update. | `work-with-data-end-to-end` |
| [Zero to launch](https://hitendra1632.github.io/skillworld/workflows/zero-to-launch/) | founder | Take an idea to a launched product with a sharp position, a brand, launch content and a weekly growth loop. | `zero-to-launch` |
<!-- END workflows -->

Install one with `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --flow <name>` (see all with `--list-flows`), or download it from its page on the [website](https://hitendra1632.github.io/skillworld/#workflows).

## Skill Scout

A tiny free skill that notices when you start a big job an autopilot already covers and offers it once. It never pushes and installs only after your yes. Get it on the [website](https://hitendra1632.github.io/skillworld/#scout) or run `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- skill-scout`. See [`scout/README.md`](scout/README.md) for ChatGPT and Gemini setups.

## Under the hood: the skills

Every Agent Skill on GitHub, scored and cut down to one winner per job.

Hundreds of repos now ship `SKILL.md` files for Claude Code, Codex, Cursor and other agents. Most are duplicates, half-finished or tied to one framework. skillworld pulls them all, scores every skill on the same rubric, keeps **one winner per job**, and publishes that final set here.

- 📥 **Pulls** every repo in [`sources.json`](sources.json): the repos from the viral "top skills" lists, plus the best repo found per vertical
- 🧮 **Scores** every skill out of 100: adoption, freshness, spec compliance, instruction quality, safety and curation ([METHODOLOGY.md](METHODOLOGY.md))
- 🧹 **Dedupes**: similar skills are clustered and only the top scorer per cluster is kept
- 🏆 **Publishes** the final set under [`skills/`](skills), grouped by vertical, each with a `SOURCE.md` scorecard and the upstream license
- 🔁 **Refreshes daily**: a GitHub Action re-pulls every source, re-scores and commits; see [CHANGELOG.md](CHANGELOG.md)

## Not an engineer? Start here

No code needed. It takes about a minute.

1. **Pick** a starter pack for your job below, or search all skills on the **[skillworld website](https://hitendra1632.github.io/skillworld/)**.
2. **Download** the ZIP. Don't unzip a single skill's ZIP.
3. **Upload** it to Claude: **Plugins → Add → Upload plugin**. Full steps with troubleshooting: **[INSTALL.md](INSTALL.md)**.

Every skill also has a plain-English card (`CARD.md`) with a "Try this" prompt you can paste straight into Claude.

## Starter packs by role

A pack is a folder of skill ZIPs plus a `START-HERE.md`. Unzip the pack, then upload each skill ZIP to Claude.

| Role | What it's for | Download |
|---|---|---|
| **Founder** | Founders testing an idea, pricing it and getting the first customers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/founder.zip) |
| **Marketer** | Marketers who write copy, plan content and grow search traffic. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/marketer.zip) |
| **Writer** | Writers and editors who want clean drafts that sound human. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/writer.zip) |
| **Designer** | Designers making posters, banners, brand kits and clean interfaces. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/designer.zip) |
| **Developer** | Developers who want better planning, specs, reviews and write-ups before and after the code. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/developer.zip) |
| **Product Manager** | Product managers doing customer and competitor research and turning it into decisions. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/product-manager.zip) |
| **Teacher** | Teachers and trainers preparing courses, slides and handouts. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/teacher.zip) |
| **Researcher** | Researchers and students finding, reading and reviewing papers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/researcher.zip) |
| **Lawyer & Finance** | People drafting simple legal documents and working with financial files. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/lawyer-finance.zip) |
| **Job Seeker** | People polishing their résumé material, portfolio and offers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/job-seeker.zip) |

## For engineers

## Install

A skill is just a folder with a `SKILL.md` in it. Installing means copying that folder to where your agent looks for skills.

**1. Get skillworld** (once):

```bash
git clone --depth 1 https://github.com/Hitendra1632/skillworld
```

**2. Copy a skill into your agent's folder.** Run these from the folder where you cloned. Swap `engineering/systematic-debugging` for any skill under [`skills/`](skills).

| Agent | All your projects | One project only |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| Antigravity CLI | `~/.agents/skills/` | `.agents/skills/` |

**Claude Code**

```bash
mkdir -p ~/.claude/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.claude/skills/
```

**OpenAI Codex**

```bash
mkdir -p ~/.agents/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.agents/skills/
```

**Cursor**

```bash
mkdir -p ~/.cursor/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.cursor/skills/
```

**GitHub Copilot**

```bash
mkdir -p ~/.copilot/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.copilot/skills/
```

**Gemini CLI**

```bash
mkdir -p ~/.gemini/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.gemini/skills/
```

Google replaced Gemini CLI with Antigravity CLI for free, Google AI Pro and Ultra users on 18 June 2026; Gemini Code Assist Standard or Enterprise licences and paid API keys still have Gemini CLI. For Antigravity CLI, copy into the folders in its row above.

**Claude app (claude.ai and desktop)**

1. Zip the skill folder (the folder itself, not just the files inside it):
   ```bash
   (cd skillworld/skills/engineering && zip -r ~/systematic-debugging.zip systematic-debugging)
   ```
2. In Claude, open **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and pick the ZIP.
3. Turn the skill on. Code execution must be enabled in your settings.

**Windows (PowerShell)**: change the last folder to match your agent.

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse skillworld\skills\engineering\systematic-debugging "$HOME\.claude\skills\"
```

**3. Start a new session** and ask for the task as usual; the agent picks up the skill when it fits. You can also name it ("use the systematic-debugging skill").

**Whole vertical:** add `/*` to copy every skill in it, e.g. `cp -r skillworld/skills/design-frontend/* ~/.claude/skills/`.

**Update:** run `git -C skillworld pull`, then copy again. **Remove:** delete the skill's folder.

Don't install everything. Agents choose worse when they have hundreds of skills loaded. Pick 10–20 from the verticals you actually work in. Some skills also need tools from their original repo (check the skill's `SOURCE.md`), and skills can include scripts, so read one before you install it.

## Engineer starter pack

If you only install a handful, start with these:

| Job | Skill |
|---|---|
| Think before building | `brainstorming`, `grill-me`, `to-spec` |
| Plan and execute | `writing-plans`, `executing-plans`, `planning-with-files` |
| Debug and test | `systematic-debugging`, `test-driven-development`, `verification-before-completion` |
| Keep code lean | `ponytail`, `ponytail-review` |
| Up-to-date library docs | `find-docs` (Context7) |
| UI that doesn't look AI-made | `impeccable`, `design-taste-frontend`, `unslop`, `hallmark`, `frontend-design` |
| Security | `security-audit` (Cloudflare) |
| SEO and AI search | `ai-seo`, `seo-geo` |
| Writing | `humanizer` |
| Build your own skills | `skill-creator`, `mcp-builder` |

## How the repo is organised

```
skills/<vertical>/<skill>/    final set (SKILL.md + upstream files + SOURCE.md scorecard)
LEADERBOARD.md                every skill, ranked within its vertical
data/skills.csv|json          raw scores for all skills
data/repos.json               per-repo stats
sources.json                  which repos are tracked (add yours with a PR)
curation.json                 reviewed overrides: category fixes, exclusions, pins
scripts/                      fetch.py (pull) and evaluate.py (score, rank, build)
```

## Credits and licenses

Every skill here belongs to its upstream author and keeps its upstream license. Each vendored folder has a `SOURCE.md` linking back and a copy of the upstream license (`LICENSE.txt` or `UPSTREAM-LICENSE`). Only repos with permissive licenses (MIT, Apache-2.0, CC-BY) are vendored. If you're an author and want a skill removed or re-pointed, open an issue. The skillworld scripts and docs are MIT.


## The final set (364 skills)

_Last updated 2027-01-02 · 8655 skills scored from 120 repos. Full ranking: [LEADERBOARD.md](LEADERBOARD.md)._


<details><summary><b>Mobile Development</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`jetpack-compose-performance`](skills/mobile/jetpack-compose-performance) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/jetpack-compose/jetpack-compose-performance) | Diagnose and optimize Android Jetpack Compose UI code. Use this skill when analyzing performance bottlenecks of existing |
| [`leanback-to-compose-tv-migration`](skills/mobile/leanback-to-compose-tv-migration) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/tv/leanback-to-compose-tv-migration) | Migrate Android TV apps from legacy Leanback UI Toolkit, Android Views, or Support Fragments to Jetpack Compose for TV ( |
| [`wear-compose-m3`](skills/mobile/wear-compose-m3) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/wear/wear-compose-m3) | Guidance for Wear OS Compose Material3 (Wear Compose Material 3 / Wear Compose Material3) Android watch and wearable app |
| [`swift-expert`](skills/mobile/swift-expert) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/swift-expert) | Builds iOS/macOS/watchOS/tvOS applications, implements SwiftUI views and state management, designs protocol-oriented arc |
| [`flutter-expert`](skills/mobile/flutter-expert) | 84.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/flutter-expert) | Use when building cross-platform applications with Flutter 3+ and Dart. Invoke for widget development, Riverpod/Bloc sta |
| [`expo-migrate-module`](skills/mobile/expo-migrate-module) | 83.7 | [expo/skills](https://github.com/expo/skills/tree/main/plugins/expo-experiments/skills/expo-migrate-module) | Migrate an existing Expo native module from the Expo Modules API 1.0 definition DSL to 2.0 (v2) with Apple/Swift macros  |
| [`react-native-expert`](skills/mobile/react-native-expert) | 83.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/react-native-expert) | Builds, optimizes, and debugs cross-platform mobile applications with React Native and Expo. Implements navigation hiera |
| [`ios-sync`](skills/mobile/ios-sync) | 83.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/ios-sync) | Regenerate the iOS debug bridge against the latest upstream gstack templates. Use for: resync the ios debug bridge, rege |
| [`android-for-cars-parked-apps`](skills/mobile/android-for-cars-parked-apps) | 82.8 | [android/skills](https://github.com/android/skills/tree/main/cars/android-for-cars-parked-apps) | Adapt existing Android video streaming apps, games, and web browsers to run as parked apps on Android Auto and Android A |
| [`app-store-optimization`](skills/mobile/app-store-optimization) | 82.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/app-store-optimization) | Use for any App Store or Google Play listing, keyword, ranking or review question, before writing metadata. Scores the l |
| [`ios-clean`](skills/mobile/ios-clean) | 82.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/ios-clean) | Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS app. Use for: clean the ios debug bridge, remove |
| [`ios-fix`](skills/mobile/ios-fix) | 82.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/ios-fix) | Autonomous iOS bug fixer. Use for: fix this ios bug, patch the iphone app. (gstack) |
| [`expo-app-clip`](skills/mobile/expo-app-clip) | 82.1 | [expo/skills](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-app-clip) | Add an iOS App Clip target to an Expo app. Use when the user mentions App Clip, AASA, apple-app-site-association, appcli |
| [`app-store-screenshots`](skills/mobile/app-store-screenshots) | 81.6 | [ParthJadhav/app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots/tree/main/skills/app-store-screenshots) | Use when building App Store or Google Play screenshot pages, generating exportable marketing screenshots for iOS, vision |
| [`cisco-ios-patterns`](skills/mobile/cisco-ios-patterns) | 81.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/cisco-ios-patterns) | Cisco IOS and IOS-XE review patterns for show commands, config hierarchy, wildcard masks, ACL placement, interface hygie |
| [`eas-workflows`](skills/mobile/eas-workflows) | 80.7 | [expo/skills](https://github.com/expo/skills/tree/main/plugins/expo/skills/eas-workflows) | Helps understand and write EAS workflow YAML files for Expo projects. Use this skill when the user asks about CI/CD or w |
| [`eas-app-stores`](skills/mobile/eas-app-stores) | 79.7 | [expo/skills](https://github.com/expo/skills/tree/main/plugins/expo/skills/eas-app-stores) | Build and submit iOS and Android apps with EAS to TestFlight, the App Store, or Google Play. Supports Expo and other Rea |
| [`code-review`](skills/mobile/code-review) | 77.8 | [evanca/flutter-ai-rules](https://github.com/evanca/flutter-ai-rules/tree/main/skills/code-review) | Use when asked to review a PR, MR, branch, or diff, audit changed files, or check code quality. |
| [`ui-review`](skills/mobile/ui-review) | 77.6 | [rshankras/claude-code-apple-skills](https://github.com/rshankras/claude-code-apple-skills/tree/main/skills/ios/ui-review) | Review SwiftUI code for iOS/watchOS Human Interface Guidelines compliance, font usage, Dynamic Type support, and accessi |
| [`projected-hardware`](skills/mobile/projected-hardware) | 75.8 | [android/skills](https://github.com/android/skills/tree/main/xr/projected-hardware) | Provides instructions and workflows for accessing and managing hardware on Android XR projected devices, such as audio g |

</details>

<details><summary><b>Education & Teaching</b> — 6 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`syllabus`](skills/education/syllabus) | 82.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/research/syllabus/skills/syllabus) | Use when the user shares a course syllabus or outline and wants supplementary readings. Groups topics with topic_grouper |
| [`k12-lesson-plan-creation`](skills/education/k12-lesson-plan-creation) | 74.1 | [anthropics/k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills/tree/main/plugin/skills/k12-lesson-plan-creation) | Creates a lesson plan, student-facing materials, and observation template. Load this skill BEFORE asking the teacher any |
| [`socratic-tutor`](skills/education/socratic-tutor) | 73.7 | [janestreet/agent_skills](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) | Structured Socratic tutoring when the user explicitly asks to be taught, quizzed, or drilled to mastery on a topic: diag |
| [`k12-check-for-understanding`](skills/education/k12-check-for-understanding) | 73.1 | [anthropics/k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills/tree/main/plugin/skills/k12-check-for-understanding) | Creates a Check for Understanding (CFU) for a math topic or standard: 1–3 targeted formative items whose distractors com |
| [`k12-lesson-differentiation`](skills/education/k12-lesson-differentiation) | 73.1 | [anthropics/k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills/tree/main/plugin/skills/k12-lesson-differentiation) | Adapts an existing K-12 lesson (math, ELA, science, or social studies) for students at different proficiency levels (bel |
| [`ai-tutor`](skills/education/ai-tutor) | 70.6 | [lynote-ai/ai-study-guide-maker](https://github.com/lynote-ai/ai-study-guide-maker/tree/main/skills/ai-tutor) | A study agent for the user's own materials (notes, PDFs, slides, transcripts in a folder) that works toward their exam d |

</details>

<details><summary><b>Finance & Legal</b> — 14 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`earnings-analysis`](skills/finance-legal/earnings-analysis) | 89.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/agent-plugins/earnings-reviewer/skills/earnings-analysis) | Create professional equity research earnings update reports (8-12 pages, 3,000-5,000 words) analyzing quarterly results  |
| [`dividend-analysis`](skills/finance-legal/dividend-analysis) | 82.9 | [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading/tree/main/agent/src/skills/dividend-analysis) | Dividend investing, payout quality, ex-dates and yield traps. |
| [`stock-analysis`](skills/finance-legal/stock-analysis) | 82.0 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/finance/skills/stock-analysis) | Analyze, research or value a listed stock or company (US, global, NSE or BSE) with verified data, ratios, scores and val |
| [`draft-nda`](skills/finance-legal/draft-nda) | 81.6 | [phuryn/pm-skills](https://github.com/phuryn/pm-skills/tree/main/pm-toolkit/skills/draft-nda) | Draft a detailed Non-Disclosure Agreement between two parties covering information types, jurisdiction, and clauses need |
| [`privacy-policy`](skills/finance-legal/privacy-policy) | 79.6 | [phuryn/pm-skills](https://github.com/phuryn/pm-skills/tree/main/pm-toolkit/skills/privacy-policy) | Draft a detailed privacy policy covering data types, jurisdiction, GDPR and compliance considerations, and clauses needi |
| [`hipaa-compliance`](skills/finance-legal/hipaa-compliance) | 79.6 | [Sushegaad/Claude-Skills-Governance-Risk-and-Compliance](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance/tree/main/plugins/hipaa-compliance/skills/hipaa-compliance) | Expert HIPAA compliance assistant for healthcare and software contexts. Use this skill whenever the user mentions HIPAA, |
| [`gdpr-compliance`](skills/finance-legal/gdpr-compliance) | 78.6 | [Sushegaad/Claude-Skills-Governance-Risk-and-Compliance](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance/tree/main/plugins/gdpr-compliance/skills/gdpr-compliance) | Expert GDPR compliance assistant covering all four core workflows: (1) auditing code and systems for GDPR violations, (2 |
| [`eu-ai-act`](skills/finance-legal/eu-ai-act) | 77.4 | [Sushegaad/Claude-Skills-Governance-Risk-and-Compliance](https://github.com/Sushegaad/Claude-Skills-Governance-Risk-and-Compliance/tree/main/plugins/eu-ai-act/skills/eu-ai-act) | EU AI Act (Regulation (EU) 2024/1689) compliance advisor - risk classification across all four tiers, all prohibited pra |
| [`audit-xls`](skills/finance-legal/audit-xls) | 75.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/agent-plugins/earnings-reviewer/skills/audit-xls) | Audit a spreadsheet for formula accuracy, errors, and common mistakes. Scopes to a selected range, a single sheet, or th |
| [`process-letter`](skills/finance-legal/process-letter) | 75.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/vertical-plugins/investment-banking/skills/process-letter) | Draft process letters and bid instructions for sell-side M&A processes. Covers initial indication of interest (IOI) inst |
| [`ai-readiness`](skills/finance-legal/ai-readiness) | 75.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/vertical-plugins/private-equity/skills/ai-readiness) | Scan the portfolio for the highest-leverage AI opportunities and rank where to deploy operating-partner time. Ingests qu |
| [`unit-economics`](skills/finance-legal/unit-economics) | 75.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/vertical-plugins/private-equity/skills/unit-economics) | Analyze unit economics for PE targets — ARR cohorts, LTV/CAC, net retention, payback periods, revenue quality, and margi |
| [`thesis-tracker`](skills/finance-legal/thesis-tracker) | 72.6 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/vertical-plugins/equity-research/skills/thesis-tracker) | Maintain and update investment theses for portfolio positions and watchlist names. Track key data points, catalysts, and |
| [`deal-tracker`](skills/finance-legal/deal-tracker) | 72.6 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/vertical-plugins/investment-banking/skills/deal-tracker) | Track multiple live deals with milestones, deadlines, action items, and status updates. Maintains a deal pipeline view a |

</details>

<details><summary><b>Career & Hiring</b> — 14 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`negotiation`](skills/career/negotiation) | 83.0 | [wondelai/skills](https://github.com/wondelai/skills/tree/main/negotiation) | Load before you ask for a raise, answer a job offer, negotiate a vendor or contract price, settle a pricing dispute, or  |
| [`portfolio-case-study-writer`](skills/career/portfolio-case-study-writer) | 79.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/career/portfolio-case-study-writer) | Transform resume bullets into detailed portfolio case studies with context, action, and outcome. Use when the user menti |
| [`interactive-portfolio`](skills/career/interactive-portfolio) | 79.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/interactive-portfolio) | Expert in building portfolios that actually land jobs and clients - not just showing work, but creating memorable experi |
| [`offer-comparison-analyzer`](skills/career/offer-comparison-analyzer) | 78.2 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/career/offer-comparison-analyzer) | Compare multiple job offers side-by-side with total compensation analysis. Use when the user has multiple offers and wan |
| [`cover-letter-generator`](skills/career/cover-letter-generator) | 69.0 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/cover-letter-generator) | Create personalized, compelling cover letters from resume and job description |
| [`interview-prep-generator`](skills/career/interview-prep-generator) | 69.0 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/interview-prep-generator) | Generate STAR stories, practice questions, and talking points from resume |
| [`job-description-analyzer`](skills/career/job-description-analyzer) | 69.0 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/job-description-analyzer) | Analyze job postings, calculate match scores, identify gaps, and create application strategy |
| [`linkedin-profile-optimizer`](skills/career/linkedin-profile-optimizer) | 69.0 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/linkedin-profile-optimizer) | Optimize LinkedIn profile for searchability, recruiter visibility, and engagement |
| [`resume-tailor`](skills/career/resume-tailor) | 69.0 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/resume-tailor) | Customize resume for specific job postings while maintaining truthfulness |
| [`cold-email-writer`](skills/career/cold-email-writer) | 67.4 | [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills/tree/main/skills/cold-email-writer) | Write personalized cold outreach emails to hiring managers and founders — specific, human, not a pitch deck |
| [`job-research`](skills/career/job-research) | 64.7 | [ArsenOria/tau-job-research-skills](https://github.com/ArsenOria/tau-job-research-skills/tree/main/skills/job-research) | Research current job opportunities from a user's search brief using connected Scout tools, available public-web search o |
| [`linkedin-search-plan`](skills/career/linkedin-search-plan) | 52.2 | [ArsenOria/tau-job-research-skills](https://github.com/ArsenOria/tau-job-research-skills/tree/main/skills/linkedin-search-plan) | Translate a job-search brief into focused role and location queries, ordinary LinkedIn search links and a bounded Scout  |
| [`job-search-brief`](skills/career/job-search-brief) | 49.5 | [ArsenOria/tau-job-research-skills](https://github.com/ArsenOria/tau-job-research-skills/tree/main/skills/job-search-brief) | Turn a CV, experience summary and stated preferences into an evidence-based job-search brief. Use when the user wants to |
| [`job-check`](skills/career/job-check) | 45.6 | [pedrambuilds/job-search-skill](https://github.com/pedrambuilds/job-search-skill/tree/main/skills/job-check) | Keeps fake and risky job postings off the list: asks for money or bank details, interviews only by chat app, a personal  |

</details>

<details><summary><b>Security (defensive)</b> — 15 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`security-and-hardening`](skills/security/security-and-hardening) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/security-and-hardening) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input,  |
| [`security-audit`](skills/security/security-audit) | 90.1 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/tree/main/skills/security-audit) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for sec |
| [`pci-compliance`](skills/security/pci-compliance) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/pci-compliance) | Implement PCI DSS compliance requirements for secure handling of payment card data and payment systems. Use when securin |
| [`claude-security`](skills/security/claude-security) | 86.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security/skills/claude-security) | Claude Security: scan the codebase (the whole repository or a scoped part of it), scan changes (this branch's or a pull  |
| [`rails-security`](skills/security/rails-security) | 86.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/rails-security) | Ruby on Rails security practices for Rails 7.1+ and 8.x apps. Covers production configuration, authentication, authoriza |
| [`k8s-security-policies`](skills/security/k8s-security-policies) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/kubernetes-operations/skills/k8s-security-policies) | Implement Kubernetes security policies including NetworkPolicy, Pod Security Standards, and RBAC for production-grade se |
| [`android-permissions-security`](skills/security/android-permissions-security) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/security/android-permissions-security) | Audits, detects gaps, and remediates Android permissions and IPC component security vulnerabilities. Use when reviewing  |
| [`secure-code-guardian`](skills/security/secure-code-guardian) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/secure-code-guardian) | Use when implementing authentication/authorization, securing user input, or preventing OWASP Top 10 vulnerabilities — in |
| [`sast-configuration`](skills/security/sast-configuration) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/security-scanning/skills/sast-configuration) | Configure Static Application Security Testing (SAST) tools for automated vulnerability detection in application code. Us |
| [`attack-surface-analysis`](skills/security/attack-surface-analysis) | 84.3 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security/skills/attack-surface-analysis) | Attack surface analysis: a long audit in three stages (default attack surface reduction, early reachability audit, confi |
| [`post-quantum-cryptography-check`](skills/security/post-quantum-cryptography-check) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/security/post-quantum-cryptography-check) | Read-only check of whether a project's public site, API or MCP endpoint is ready for post-quantum cryptography and prote |
| [`ai-security`](skills/security/ai-security) | 82.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/ai-security) | Use when assessing an AI/ML system or LLM agent for prompt injection, jailbreaks, model inversion, data poisoning or too |
| [`information-security-manager-iso27001`](skills/security/information-security-manager-iso27001) | 82.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/skills/information-security-manager-iso27001) | Use when designing or running an ISO 27001 ISMS in HealthTech or MedTech: risk assessment, control implementation, certi |
| [`auth-implementation-patterns`](skills/security/auth-implementation-patterns) | 82.6 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/auth-implementation-patterns) | Master authentication and authorization patterns including JWT, OAuth2, session management, and RBAC to build secure, sc |
| [`security-reviewer`](skills/security/security-reviewer) | 82.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/security-reviewer) | Identifies security vulnerabilities, generates structured audit reports with severity ratings, and provides actionable r |

</details>

<details><summary><b>SEO & AI Search</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`ai-seo`](skills/seo-ai-search/ai-seo) | 97.0 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ai-seo) | When the user wants to get cited and recommended in AI answers (ChatGPT, Perplexity, AI Overviews), or asks why AI cites |
| [`programmatic-seo`](skills/seo-ai-search/programmatic-seo) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/programmatic-seo) | When the user wants SEO pages at scale from templates and data, or asks whether a page set will rank or look thin: locat |
| [`seo-image-gen`](skills/seo-ai-search/seo-image-gen) | 93.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-image-gen) | AI image generation for SEO assets: OG/social preview images, blog hero images, schema images, product photography, info |
| [`seo-geo`](skills/seo-ai-search/seo-geo) | 93.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-geo) | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, bra |
| [`seo-hreflang`](skills/seo-ai-search/seo-hreflang) | 93.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-hreflang) | Hreflang and international SEO audit, validation, and generation. Detects common mistakes, validates language/region cod |
| [`schema`](skills/seo-ai-search/schema) | 92.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/schema) | When the user wants to add, fix, or validate schema markup (JSON-LD), or asks which type fits a page or whether some mar |
| [`seo-dataforseo`](skills/seo-ai-search/seo-dataforseo) | 91.4 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-dataforseo) | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink  |
| [`seo-content-brief`](skills/seo-ai-search/seo-content-brief) | 89.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-content-brief) | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, an |
| [`seo-cluster`](skills/seo-ai-search/seo-cluster) | 89.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-cluster) | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. Use for planning; `/ |
| [`seo-drift`](skills/seo-ai-search/seo-drift) | 89.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-drift) | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. Git f |
| [`seo-schema`](skills/seo-ai-search/seo-schema) | 89.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-schema) | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. Use only when structured data or rich-re |
| [`seo-sxo`](skills/seo-ai-search/seo-sxo) | 89.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-sxo) | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. Use when rank |
| [`seo-audit`](skills/seo-ai-search/seo-audit) | 88.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/seo-audit) | When the user wants to audit or diagnose SEO, or asks why traffic dropped, a page won't rank, or whether a setup like ca |
| [`seo-technical`](skills/seo-ai-search/seo-technical) | 88.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-technical) | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured da |
| [`seo-firecrawl`](skills/seo-ai-search/seo-firecrawl) | 88.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/firecrawl/skills/seo-firecrawl) | Full-site crawling, scraping, and site mapping via Firecrawl MCP. Use when user says "crawl site", "map site", "full cra |
| [`seo-sitemap`](skills/seo-ai-search/seo-sitemap) | 88.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-sitemap) | Analyze existing XML sitemaps or generate new ones with industry templates. Validates format, URLs, and structure. Use w |
| [`seo-publish`](skills/seo-ai-search/seo-publish) | 87.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-publish) | Last step for a blog article that already exists as a Markdown or MDX file: run this plugin's pre-publish SEO and MDX ch |
| [`seo-google`](skills/seo-ai-search/seo-google) | 86.6 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-google) | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data wit |
| [`seo-agentic`](skills/seo-ai-search/seo-agentic) | 86.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-agentic) | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and C |
| [`seo`](skills/seo-ai-search/seo) | 84.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo) | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical SEO (craw |

</details>

<details><summary><b>Marketing & Growth</b> — 26 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`ab-testing`](skills/marketing-growth/ab-testing) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ab-testing) | When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop, w |
| [`content-strategy`](skills/marketing-growth/content-strategy) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/content-strategy) | When the user wants to plan content, or asks which topic or piece to prioritize, what to write about, or why posts bring |
| [`copywriting`](skills/marketing-growth/copywriting) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copywriting) | When the user wants to write or rewrite page copy (homepage, landing, pricing, feature), or asks which headline, promise |
| [`launch`](skills/marketing-growth/launch) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/launch) | When the user wants to plan a product or feature launch, or asks whether it's ready, when to announce, or how to get not |
| [`marketing-council`](skills/marketing-growth/marketing-council) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-council) | When the user wants several expert takes on a marketing decision, or asks what a famous marketer would say about it: a s |
| [`social`](skills/marketing-growth/social) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/social) | When the user wants organic social content for LinkedIn, X, Instagram, TikTok, or Facebook, or asks what to post, which  |
| [`marketing-plan`](skills/marketing-growth/marketing-plan) | 93.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-plan) | When the user wants a full marketing or go-to-market plan for a client, an advised company, or their own product, or ask |
| [`image`](skills/marketing-growth/image) | 92.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/image) | When the user wants to create, generate, edit, or optimize marketing images, or asks which approach to take (generate, d |
| [`influencer-marketing`](skills/marketing-growth/influencer-marketing) | 92.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/influencer-marketing) | When the user wants creator, influencer, or ambassador partnerships, or asks which creators fit, what to pay, which righ |
| [`lead-magnets`](skills/marketing-growth/lead-magnets) | 91.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/lead-magnets) | When the user wants to plan or improve a lead magnet, or asks what to give away for emails or how much to ask in return  |
| [`onboarding`](skills/marketing-growth/onboarding) | 91.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/onboarding) | When the user wants better onboarding and activation, or asks why new users don't stick or what the first session should |
| [`churn-prevention`](skills/marketing-growth/churn-prevention) | 91.5 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/churn-prevention) | When the user wants to reduce churn, or asks why customers cancel, whether to offer a discount or pause: cancellation fl |
| [`paywalls`](skills/marketing-growth/paywalls) | 90.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/paywalls) | When the user wants to create or improve in-app paywalls and upgrade moments, or asks when or how hard to ask free users |
| [`popups`](skills/marketing-growth/popups) | 90.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/popups) | When the user wants to create or improve popups, modals, slide-ins, sticky bars, and banners, or asks whether one will h |
| [`ad-creative`](skills/marketing-growth/ad-creative) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ad-creative) | When the user wants to write or judge ad creative, or asks which ad, hook, or angle to run or kill: headlines, primary t |
| [`analytics`](skills/marketing-growth/analytics) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/analytics) | When the user wants to set up or audit analytics, or asks whether a metric or number is calculated right, what to track, |
| [`attribution`](skills/marketing-growth/attribution) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/attribution) | When the user wants to work out which marketing drives revenue, or asks whether a channel is really working, which numbe |
| [`offers`](skills/marketing-growth/offers) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/offers) | When the user wants to design or improve the offer itself, or asks why it isn't selling or how to add urgency honestly:  |
| [`pricing`](skills/marketing-growth/pricing) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/pricing) | When the user wants to set pricing and packaging, or asks what to charge, whether to raise prices, or how to move existi |
| [`prospecting`](skills/marketing-growth/prospecting) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/prospecting) | When the user wants to find and qualify prospects for outbound, or asks who to target first, which signal to prioritize, |
| [`sales-enablement`](skills/marketing-growth/sales-enablement) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/sales-enablement) | When the user wants sales collateral, or asks what to give a champion or rep, or how to answer an objection or make the  |
| [`ads`](skills/marketing-growth/ads) | 89.5 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ads) | When the user wants to plan, run, or fix paid ads on Google, Meta, and LinkedIn, or asks a judgement call on them: are a |
| [`emails`](skills/marketing-growth/emails) | 87.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/emails) | When the user wants to create or improve automated email sequences, or asks what to send, when, or whether an email or f |
| [`landing`](skills/marketing-growth/landing) | 78.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing/landing/skills/landing) | Use when asked for a premium single-file HTML landing page with 3D CSS, GSAP scroll effects and parallax. Locks position |
| [`postmortem`](skills/marketing-growth/postmortem) | 73.0 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/executive-mentor/skills/postmortem) | Use after a failed launch, missed quarter or bad hire. Runs a blameless 5-Whys with a change register. |
| [`content-engine`](skills/marketing-growth/content-engine) | 72.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/content-engine) | Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform camp |

</details>

<details><summary><b>Writing & Content</b> — 12 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`copy-editing`](skills/writing/copy-editing) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copy-editing) | When the user wants to edit, tighten, proofread, or refresh existing copy, or asks whether to keep, cut, or change a lin |
| [`writing-for-agents`](skills/writing/writing-for-agents) | 88.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |
| [`humanizer`](skills/writing/humanizer) | 88.1 | [blader/humanizer](https://github.com/blader/humanizer/tree/main/.) | Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose  |
| [`baoyu-article-illustrator`](skills/writing/baoyu-article-illustrator) | 84.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-article-illustrator) | Analyzes article structure, identifies positions requiring visual aids, generates illustrations with Type × Style × Pale |
| [`baoyu-cover-image`](skills/writing/baoyu-cover-image) | 84.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-cover-image) | Generates article cover images with 5 dimensions (type, palette, rendering, text, mood) combining 11 color palettes and  |
| [`baoyu-post-to-wechat`](skills/writing/baoyu-post-to-wechat) | 84.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-post-to-wechat) | Posts content to WeChat Official Account (微信公众号) via API or Chrome CDP. Supports article posting (文章) with HTML, markdow |
| [`asd-ste100`](skills/writing/asd-ste100) | 83.3 | [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill/tree/master/.) | Use when English text must be parsed without a human to resolve ambiguity — tool descriptions, error messages, inter-age |
| [`baoyu-translate`](skills/writing/baoyu-translate) | 80.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-translate) | This skill should be used when the user asks to "translate", "翻译", "精翻", "translate article", "translate to Chinese", "t |
| [`avoid-ai-writing`](skills/writing/avoid-ai-writing) | 80.3 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/avoid-ai-writing/skills/avoid-ai-writing) | Audit and rewrite prose so it stops reading as machine-generated. Use this skill when asked to remove AI-isms, clean up  |
| [`ai-writing-detector`](skills/writing/ai-writing-detector) | 79.1 | [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing/tree/main/skills/ai-writing-detector) | Use when the user asks to detect, scan, audit, score, or flag AI-writing patterns without rewriting the text, including  |
| [`content-humanizer`](skills/writing/content-humanizer) | 78.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/content-humanizer) | Make a draft sound less like AI: fix generic, robotic text with rhythm, specifics, personality and brand voice. Use when |
| [`research-paper-writing`](skills/writing/research-paper-writing) | 77.8 | [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills/tree/main/research-paper-writing) | Improve academic paper writing quality for ML/CV/NLP-style papers with clear section structure, paragraph flow, and revi |

</details>

<details><summary><b>Design & Frontend</b> — 35 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`design-system`](skills/design-frontend/design-system) | 97.9 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/design-system) | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), C |
| [`frontend-ui-engineering`](skills/design-frontend/frontend-ui-engineering) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/frontend-ui-engineering) | Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages,  |
| [`algorithmic-art`](skills/design-frontend/algorithmic-art) | 94.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users r |
| [`design`](skills/design-frontend/design) | 93.9 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/design) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud,  |
| [`ui-styling`](skills/design-frontend/ui-styling) | 93.9 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-styling) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS util |
| [`ui-ux-pro-max`](skills/design-frontend/ui-ux-pro-max) | 93.9 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, o |
| [`web-artifacts-builder`](skills/design-frontend/web-artifacts-builder) | 93.7 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies ( |
| [`accessibility-engineering`](skills/design-frontend/accessibility-engineering) | 91.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/accessibility-engineering) | Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found. Use when auditing a page or  |
| [`emil-design-eng`](skills/design-frontend/emil-design-eng) | 91.1 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/emil-design-eng) | Build and polish UI motion and the invisible details that make an interface feel great. Decides whether something should |
| [`visual-design-foundations`](skills/design-frontend/visual-design-foundations) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/visual-design-foundations) | Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use when  |
| [`banner-design`](skills/design-frontend/banner-design) | 89.9 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/banner-design) | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with op |
| [`diagram-design`](skills/design-frontend/diagram-design) | 89.7 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design/tree/main/skills/diagram-design) | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, st |
| [`unslop`](skills/design-frontend/unslop) | 89.6 | [heydamir/unslop](https://github.com/heydamir/unslop/tree/main/skills/unslop) | Turns vibecoded, AI-looking UI into a designed interface with its own character. Finds a direction from the product itse |
| [`theme-factory`](skills/design-frontend/theme-factory) | 89.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. Th |
| [`brand`](skills/design-frontend/brand) | 89.5 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/brand) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, t |
| [`baoyu-diagram`](skills/design-frontend/baoyu-diagram) | 88.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-diagram) | Create professional diagrams with configurable dark/light theme via CSS custom properties. Use this skill whenever the u |
| [`design-taste-frontend`](skills/design-frontend/design-taste-frontend) | 88.1 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill) | Design, build or critique distinctive websites, landing pages, product pages, portfolios and working web dashboards. Use |
| [`deep-think-maximum-cognitive-effort-protocol-mq8kvw92`](skills/design-frontend/deep-think-maximum-cognitive-effort-protocol-mq8kvw92) | 87.9 | [nexu-io/open-design](https://github.com/nexu-io/open-design/tree/main/plugins/community/deep-think-maximum-cognitive-effort-protocol-mq8kvw92) | Use this plugin when the user wants a maximum-effort reasoning workflow for a complex, high-stakes, or ambiguous task. |
| [`gsap-scrolltrigger`](skills/design-frontend/gsap-scrolltrigger) | 87.9 | [nexu-io/open-design](https://github.com/nexu-io/open-design/tree/main/skills/gsap-scrolltrigger) | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recomme |
| [`hatch-pet`](skills/design-frontend/hatch-pet) | 87.9 | [nexu-io/open-design](https://github.com/nexu-io/open-design/tree/main/skills/hatch-pet) | Create, repair, validate, preview, and package Codex-compatible animated pet spritesheets from character art, screenshot |
| [`pptx-html-fidelity-audit`](skills/design-frontend/pptx-html-fidelity-audit) | 87.9 | [nexu-io/open-design](https://github.com/nexu-io/open-design/tree/main/skills/pptx-html-fidelity-audit) | Audit a python-pptx export against its source HTML deck, identify layout/content drift (footer overflow, cropped content |
| [`impeccable`](skills/design-frontend/impeccable) | 87.7 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/main/.claude/skills/impeccable) | Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages, dashboards, app UI, com |
| [`canvas-design`](skills/design-frontend/canvas-design) | 87.3 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user  |
| [`apple-design`](skills/design-frontend/apple-design) | 87.1 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/apple-design) | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing  |
| [`mobile-native`](skills/design-frontend/mobile-native) | 87.1 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/mobile-native) | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from som |
| [`design-shotgun`](skills/design-frontend/design-shotgun) | 86.7 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-shotgun) | Design shotgun: generate AI design variants, open a comparison board, get feedback, iterate. Use for: explore design var |
| [`hallmark`](skills/design-frontend/hallmark) | 86.2 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/main/skills/hallmark) | Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design som |
| [`design-consultation`](skills/design-frontend/design-consultation) | 86.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-consultation) | Design consultation: researches your space, proposes a complete design system, and previews fonts and colors. Use for: d |
| [`interaction-design`](skills/design-frontend/interaction-design) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/interaction-design) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish t |
| [`mobile-ios-design`](skills/design-frontend/mobile-ios-design) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/mobile-ios-design) | Master iOS Human Interface Guidelines and SwiftUI patterns for building native iOS apps. Use when designing iOS interfac |
| [`web-component-design`](skills/design-frontend/web-component-design) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/web-component-design) | Master React, Vue, and Svelte component patterns including CSS-in-JS, composition strategies, and reusable component arc |
| [`playground`](skills/design-frontend/playground) | 86.1 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/playground/skills/playground) | Creates interactive HTML playgrounds — self-contained single-file explorers that let users configure something visually  |
| [`frontend-design`](skills/design-frontend/frontend-design) | 83.7 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthe |
| [`stageshow`](skills/design-frontend/stageshow) | 82.7 | [benjitaylor/skills](https://github.com/benjitaylor/skills/tree/main/stageshow) | Build faux product UI that looks like a real product, as a still illustration or an animated demo with a cursor. Browser |
| [`hairline-create`](skills/design-frontend/hairline-create) | 81.3 | [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline/tree/main/skills/hairline-create) | Use when someone asks for a new Hairline figure, or runs /hairline-create with an idea. Draws one isometric line figure  |

</details>

<details><summary><b>Documents & Office</b> — 12 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`pptx`](skills/docs-office/pptx) | 98.3 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pptx) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creatin |
| [`doc-coauthoring`](skills/docs-office/doc-coauthoring) | 93.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, pr |
| [`docx`](skills/docs-office/docx) | 91.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/docx) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templat |
| [`pdf`](skills/docs-office/pdf) | 90.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pdf) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables fr |
| [`pitch-deck`](skills/docs-office/pitch-deck) | 89.0 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/agent-plugins/pitch-agent/skills/pitch-deck) | Populates investment banking pitch deck templates with data from source files. Use when: user provides a PowerPoint temp |
| [`xlsx`](skills/docs-office/xlsx) | 87.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/xlsx) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to:  |
| [`esign-field-placement`](skills/docs-office/esign-field-placement) | 86.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/esign-field-placement) | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automa |
| [`baoyu-slide-deck`](skills/docs-office/baoyu-slide-deck) | 84.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-slide-deck) | Generates professional slide deck images from content. Creates outlines with style instructions, then generates individu |
| [`pdf-processing-pro`](skills/docs-office/pdf-processing-pro) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/document-processing/pdf-processing-pro) | Production-ready PDF processing with forms, tables, OCR, validation, and batch operations. Use when working with complex |
| [`baoyu-url-to-markdown`](skills/docs-office/baoyu-url-to-markdown) | 83.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-url-to-markdown) | Fetch any URL and convert to markdown using baoyu-fetch CLI (Chrome CDP with site-specific adapters). Built-in adapters  |
| [`presenting-conference-talks`](skills/docs-office/presenting-conference-talks) | 83.5 | [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/main/20-ml-paper-writing/presenting-conference-talks) | Generates conference presentation slides (Beamer LaTeX PDF and editable PPTX) from a compiled paper with speaker notes a |
| [`make-pdf`](skills/docs-office/make-pdf) | 83.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/make-pdf) | Read first before any PDF (skip ReportLab, WeasyPrint or fpdf): one command turns markdown into a PDF. Use for: create p |

</details>

<details><summary><b>Product & Business</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`customer-research`](skills/product-strategy/customer-research) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/customer-research) | When the user wants to run or synthesize customer research, or asks what customer quotes, reviews, or feedback really me |
| [`product-marketing`](skills/product-strategy/product-marketing) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/product-marketing) | When the user wants to create or update the product marketing context doc (.agents/product-marketing.md), or asks what b |
| [`interview-me`](skills/product-strategy/interview-me) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/interview-me) | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at |
| [`competitive-landscape`](skills/product-strategy/competitive-landscape) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/competitive-landscape) | Analyze competition, identify differentiation opportunities, and develop winning market positioning strategies using Por |
| [`startup-financial-modeling`](skills/product-strategy/startup-financial-modeling) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/startup-financial-modeling) | Build comprehensive 3-5 year financial models with revenue projections, cost structures, cash flow analysis, and scenari |
| [`startup-metrics-framework`](skills/product-strategy/startup-metrics-framework) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/startup-metrics-framework) | Track, calculate, and optimize key performance metrics for SaaS, marketplace, consumer, and B2B startups from seed throu |
| [`team-composition-analysis`](skills/product-strategy/team-composition-analysis) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/team-composition-analysis) | Design optimal team structures, hiring plans, compensation strategies, and equity allocation for early-stage startups fr |
| [`competitor-profiling`](skills/product-strategy/competitor-profiling) | 89.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling) | When the user wants to research competitors into dated profiles, or asks what a rival charges, claims, or is doing, or w |
| [`to-questionnaire`](skills/product-strategy/to-questionnaire) | 89.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`breakdown-diagnosis`](skills/product-strategy/breakdown-diagnosis) | 88.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-for-manufacturing/skills/breakdown-diagnosis) | When a machine goes down, reads the sensor window before the failure, the asset's maintenance history including the free |
| [`competitive-analysis`](skills/product-strategy/competitive-analysis) | 88.2 | [anthropics/financial-services](https://github.com/anthropics/financial-services/tree/main/plugins/agent-plugins/market-researcher/skills/competitive-analysis) | Framework for building competitive landscape decks — market positioning, competitor deep-dives, comparative analysis, st |
| [`play-billing-library-version-upgrade`](skills/product-strategy/play-billing-library-version-upgrade) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/play/play-billing-library-version-upgrade) | Use this skill when upgrading or migrating an Android project from any legacy Google Play Billing Library (PBL) version  |
| [`paypal-integration`](skills/product-strategy/paypal-integration) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/paypal-integration) | Integrate PayPal payment processing with support for express checkout, subscriptions, and refund management. Use when im |
| [`seo-competitor-pages`](skills/product-strategy/seo-competitor-pages) | 84.0 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-competitor-pages) | Generate SEO-optimized competitor comparison and alternatives pages. Covers "X vs Y" layouts, "alternatives to X" pages, |
| [`ceo-advisor`](skills/product-strategy/ceo-advisor) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/ceo-advisor) | Executive leadership guidance for strategic decision-making, organizational development, and stakeholder management. Inc |
| [`cto-advisor`](skills/product-strategy/cto-advisor) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/cto-advisor) | Technical leadership guidance for engineering teams, architecture decisions, and technology strategy. Includes tech debt |
| [`product-manager-toolkit`](skills/product-strategy/product-manager-toolkit) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/product-manager-toolkit) | Comprehensive toolkit for product managers including RICE prioritization, customer interview analysis, PRD templates, di |
| [`before-you-build`](skills/product-strategy/before-you-build) | 83.4 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/before-you-build/skills/before-you-build) | Pre-build product and feature risk review for founders, product managers, and AI-assisted builders. Use this skill when  |
| [`competitive-intel`](skills/product-strategy/competitive-intel) | 82.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills/competitive-intel) | Use for competitor analysis, battlecards, win/loss review or positioning against alternatives. Builds a tracking system  |
| [`stripe-integration`](skills/product-strategy/stripe-integration) | 80.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/stripe-integration) | Implement Stripe payment processing for robust, PCI-compliant payment flows including checkout, subscriptions, and webho |

</details>

<details><summary><b>Science & Research</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`aeon`](skills/science-research/aeon) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/aeon) | This skill should be used for time series machine learning tasks including classification, regression, clustering, forec |
| [`benchling-integration`](skills/science-research/benchling-integration) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/benchling-integration) | Benchling Python SDK and REST API integration for registry entities, inventory, ELN entries, workflows, Benchling Apps,  |
| [`cellxgene-census`](skills/science-research/cellxgene-census) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/cellxgene-census) | Queries the CZ CELLxGENE Census programmatically for versioned public single-cell and spatial transcriptomics data. Use  |
| [`flowkit`](skills/science-research/flowkit) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/flowkit) | Analyzes flow cytometry data with FlowKit, including spillover compensation, logicle and biexponential transforms, hiera |
| [`literature-review`](skills/science-research/literature-review) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/literature-review) | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other |
| [`neurokit2`](skills/science-research/neurokit2) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/neurokit2) | Builds and audits reproducible NeuroKit2 research workflows for physiological time-series preprocessing, event/interval  |
| [`neuropixels-analysis`](skills/science-research/neuropixels-analysis) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/neuropixels-analysis) | Analyzes Neuropixels extracellular recordings end-to-end with SpikeInterface. Covers loading SpikeGLX/Open Ephys/NWB dat |
| [`openpiv`](skills/science-research/openpiv) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/openpiv) | Performs Particle Image Velocimetry (PIV) analysis with OpenPIV. Use when extracting velocity fields from PIV image pair |
| [`paper-lookup`](skills/science-research/paper-lookup) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/paper-lookup) | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA s |
| [`pennylane`](skills/science-research/pennylane) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pennylane) | Builds and differentiates PennyLane quantum circuits, hybrid PyTorch or JAX models, molecular VQE and QAOA workflows. Us |
| [`polars-bio`](skills/science-research/polars-bio) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/polars-bio) | Performs genomic interval overlap, nearest, merge, coverage, complement and subtraction on Polars DataFrames, and reads  |
| [`pybamm`](skills/science-research/pybamm) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pybamm) | Simulates lithium-ion battery charge, discharge and rest experiments with PyBaMM, records parameter-set provenance, chec |
| [`pyhealth`](skills/science-research/pyhealth) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pyhealth) | Builds and validates PyHealth clinical machine-learning pipelines for EHR, signals, imaging, and medical codes. Use for  |
| [`qutip`](skills/science-research/qutip) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/qutip) | Simulate and audit closed and open quantum-system models with QuTiP 5, including deterministic, trajectory, steady-state |
| [`scholar-evaluation`](skills/science-research/scholar-evaluation) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scholar-evaluation) | Provides qualitative-first, evidence-traceable developmental review of scholarly works and audit low-stakes research-ass |
| [`shap`](skills/science-research/shap) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/shap) | Explain and audit machine-learning predictions with SHAP. Use for selecting SHAP explainers and maskers, computing and v |
| [`simpy`](skills/science-research/simpy) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/simpy) | Builds, inspects, tests, and analyzes bounded process-based discrete-event simulations with SimPy. Use for event schedul |
| [`treatment-plans`](skills/science-research/treatment-plans) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/treatment-plans) | Formats and structurally validates local treatment-plan documentation after clinical decisions have already been supplie |
| [`uncertainty-and-units`](skills/science-research/uncertainty-and-units) | 89.9 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/uncertainty-and-units) | Tracks physical units and propagates measurement uncertainty in scientific calculations using pint and uncertainties. Us |
| [`last30days`](skills/science-research/last30days) | 82.4 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill/tree/main/skills/last30days) | Research the last 30 days; doctor diagnoses broken sources. |

</details>

<details><summary><b>Data, AI & ML</b> — 26 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`sql-optimization-patterns`](skills/data-ai/sql-optimization-patterns) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/sql-optimization-patterns) | Master SQL query optimization, indexing strategies, and EXPLAIN analysis to dramatically improve database performance an |
| [`prompt-engineering-patterns`](skills/data-ai/prompt-engineering-patterns) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-application-dev/skills/prompt-engineering-patterns) | This skill should be used when the user asks to "optimize a prompt", "improve prompt performance", "design a prompt temp |
| [`dataset-curation`](skills/data-ai/dataset-curation) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/dataset-curation) | Prepare, format, and validate datasets for supervised fine-tuning and preference training. Use when converting raw data  |
| [`eval-harness-first`](skills/data-ai/eval-harness-first) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/eval-harness-first) | Build the evaluation harness that gates every fine-tuning run — golden sets, per-failure-mode graders, judge calibration |
| [`eval-plan`](skills/data-ai/eval-plan) | 87.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/eval-plan) | Run a private experiment within its approved budget, or check an eval before publishing numbers. Use for: plan an eval,  |
| [`checkpoint-promotion`](skills/data-ai/checkpoint-promotion) | 87.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/checkpoint-promotion) | Gate fine-tuned checkpoints with drift budgets, paired comparison, and forgetting checks before promotion. Use after a t |
| [`hf-cloud-serving-image-selection`](skills/data-ai/hf-cloud-serving-image-selection) | 86.6 | [huggingface/skills](https://github.com/huggingface/skills/tree/main/skills/hf-cloud-serving-image-selection) | Pick the right serving container for a SageMaker model deployment and find its current image URI. Use this skill wheneve |
| [`huggingface-spaces`](skills/data-ai/huggingface-spaces) | 86.6 | [huggingface/skills](https://github.com/huggingface/skills/tree/main/skills/huggingface-spaces) | Build, deploy, and maintain applications on Hugging Face Spaces — Gradio / Docker / Static SDKs, ZeroGPU and dedicated h |
| [`huggingface-vision-trainer`](skills/data-ai/huggingface-vision-trainer) | 86.6 | [huggingface/skills](https://github.com/huggingface/skills/tree/main/skills/huggingface-vision-trainer) | Trains and fine-tunes vision models for object detection (D-FINE, RT-DETR v2, DETR, YOLOS), image classification (timm m |
| [`preference-optimization`](skills/data-ai/preference-optimization) | 86.5 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/preference-optimization) | Align a fine-tuned model with preference data using DPO, ORPO, KTO, or SimPO. Use when preference pairs or thumbs-up/dow |
| [`langchain-architecture`](skills/data-ai/langchain-architecture) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-application-dev/skills/langchain-architecture) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building La |
| [`litert-runtime`](skills/data-ai/litert-runtime) | 85.8 | [android/skills](https://github.com/android/skills/tree/main/device-ai/litert/litert-runtime) | Configures and implements LiteRT (.tflite) on-device inference on Android in Kotlin with the CompiledModel API (CPU, GPU |
| [`fine-tuning-expert`](skills/data-ai/fine-tuning-expert) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/fine-tuning-expert) | Use when fine-tuning LLMs, training custom models, or adapting foundation models for specific tasks. Invoke for configur |
| [`pandas-pro`](skills/data-ai/pandas-pro) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/pandas-pro) | Performs pandas DataFrame operations for data analysis, manipulation, and transformation. Use when working with pandas D |
| [`rag-architect`](skills/data-ai/rag-architect) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/rag-architect) | Designs and implements production-grade RAG systems by chunking documents, generating embeddings, configuring vector sto |
| [`spark-engineer`](skills/data-ai/spark-engineer) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/spark-engineer) | Use when writing Spark jobs, debugging performance issues, or configuring cluster settings for Apache Spark applications |
| [`sql-pro`](skills/data-ai/sql-pro) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/sql-pro) | Optimizes SQL queries, designs database schemas, and troubleshoots performance issues. Use when a user asks why their qu |
| [`data-quality-frameworks`](skills/data-ai/data-quality-frameworks) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/data-engineering/skills/data-quality-frameworks) | Implement data quality validation with Great Expectations, dbt tests, and data contracts. Use when building data quality |
| [`hads`](skills/data-ai/hads) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/documentation-standards/skills/hads) | Use when writing technical documentation that needs to be readable by both humans and AI models, converting existing doc |
| [`evaluation-methodology`](skills/data-ai/evaluation-methodology) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/plugin-eval/skills/evaluation-methodology) | PluginEval quality methodology, covering dimensions, rubrics, and scoring formulas. Use this skill when understanding ho |
| [`litert-lm`](skills/data-ai/litert-lm) | 84.8 | [android/skills](https://github.com/android/skills/tree/main/device-ai/litert/litert-lm) | Builds an Android app running an open text LLM on-device (CPU or GPU) with the LiteRT-LM Kotlin API (com.google.ai.edge. |
| [`finetuning-method-selection`](skills/data-ai/finetuning-method-selection) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/finetuning-method-selection) | Decide whether to fine-tune at all, and route to the right method (SFT, DPO/ORPO/KTO, GRPO/RLVR, continued pretraining)  |
| [`lora-qlora-recipes`](skills/data-ai/lora-qlora-recipes) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/lora-qlora-recipes) | Configure LoRA and QLoRA supervised fine-tuning with current best-practice hyperparameters. Use when writing or reviewin |
| [`ml-pipeline-workflow`](skills/data-ai/ml-pipeline-workflow) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/machine-learning-ops/skills/ml-pipeline-workflow) | Build end-to-end MLOps pipelines from data preparation through model training, validation, and production deployment. Us |
| [`cocoindex`](skills/data-ai/cocoindex) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/cocoindex) | Comprehensive toolkit for developing with the CocoIndex library. Use when users need to create data transformation pipel |
| [`prompt-caching-strategy`](skills/data-ai/prompt-caching-strategy) | 80.6 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/prompt-caching-strategy) | Optimize LLM prompt caching hit rate to reduce API costs and improve latency. Analyzes prompt structure, identifies cach |

</details>

<details><summary><b>DevOps & Cloud</b> — 15 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`observability-and-instrumentation`](skills/devops-cloud/observability-and-instrumentation) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/observability-and-instrumentation) | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerti |
| [`ci-cd-and-automation`](skills/devops-cloud/ci-cd-and-automation) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/ci-cd-and-automation) | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to au |
| [`cost-optimization`](skills/devops-cloud/cost-optimization) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/cost-optimization) | Optimize cloud costs across AWS, Azure, GCP, and OCI through resource rightsizing, tagging strategies, reserved instance |
| [`incident-runbook-templates`](skills/devops-cloud/incident-runbook-templates) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/incident-response/skills/incident-runbook-templates) | Create structured incident response runbooks with step-by-step procedures, escalation paths, and recovery actions. Use t |
| [`python-observability`](skills/devops-cloud/python-observability) | 90.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/python-development/skills/python-observability) | Python observability patterns including structured logging, metrics, and distributed tracing. Use when adding logging, i |
| [`postmortem-writing`](skills/devops-cloud/postmortem-writing) | 87.7 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/incident-response/skills/postmortem-writing) | Write effective blameless postmortems with root cause analysis, timelines, and action items. Use when conducting inciden |
| [`canary`](skills/devops-cloud/canary) | 87.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/canary) | Post-deploy canary monitoring. Use for: monitor after deploy, canary check. (gstack) |
| [`setup-deploy`](skills/devops-cloud/setup-deploy) | 87.3 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/setup-deploy) | Configure deployment settings for /land-and-deploy. Use for: configure deploy, setup deployment. (gstack) |
| [`kubernetes-patterns`](skills/devops-cloud/kubernetes-patterns) | 86.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/kubernetes-patterns) | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl deb |
| [`deployment-pipeline-design`](skills/devops-cloud/deployment-pipeline-design) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cicd-automation/skills/deployment-pipeline-design) | Design multi-stage CI/CD pipelines with approval gates, security checks, and deployment orchestration. Use this skill wh |
| [`hybrid-cloud-networking`](skills/devops-cloud/hybrid-cloud-networking) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/hybrid-cloud-networking) | Configure secure, high-performance connectivity between on-premises infrastructure and cloud platforms using VPN and ded |
| [`terraform-module-library`](skills/devops-cloud/terraform-module-library) | 86.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/terraform-module-library) | Build reusable Terraform modules for AWS, Azure, GCP, and OCI infrastructure following infrastructure-as-code best pract |
| [`cli-developer`](skills/devops-cloud/cli-developer) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/cli-developer) | Use when building CLI tools, implementing argument parsing, or adding interactive prompts. Invoke for parsing flags and  |
| [`cloud-architect`](skills/devops-cloud/cloud-architect) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/cloud-architect) | Designs cloud architectures, creates migration plans, generates cost optimization recommendations, and produces disaster |
| [`terraform-engineer`](skills/devops-cloud/terraform-engineer) | 85.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/terraform-engineer) | Use when implementing infrastructure as code with Terraform across AWS, Azure, or GCP. Invoke for module development (cr |

</details>

<details><summary><b>Agents, MCP & Skill Building</b> — 16 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`skill-creator`](skills/agents-skills/skill-creator) | 100 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a sk |
| [`writing-skills`](skills/agents-skills/writing-skills) | 100.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/writing-skills) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
| [`mcp-builder`](skills/agents-skills/mcp-builder) | 96.9 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services |
| [`subagent-driven-development`](skills/agents-skills/subagent-driven-development) | 96.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/subagent-driven-development) | Use when executing implementation plans with independent tasks in the current session |
| [`agent-development`](skills/agents-skills/agent-development) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/agent-development) | This skill should be used when the user asks to "create an agent", "add an agent", "write a subagent", "agent frontmatte |
| [`command-development`](skills/agents-skills/command-development) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/command-development) | This skill should be used when the user asks to "create a slash command", "add a command", "write a custom command", "de |
| [`mcp-integration`](skills/agents-skills/mcp-integration) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/mcp-integration) | This skill should be used when the user asks to "add MCP server", "integrate MCP", "configure MCP in plugin", "use .mcp. |
| [`plugin-settings`](skills/agents-skills/plugin-settings) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/plugin-settings) | This skill should be used when the user asks about "plugin settings", "store plugin configuration", "user-configurable p |
| [`plugin-structure`](skills/agents-skills/plugin-structure) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/plugin-structure) | This skill should be used when the user asks to "create a plugin", "scaffold a plugin", "understand plugin structure", " |
| [`claude-api`](skills/agents-skills/claude-api) | 91.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/claude-api) | Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, to |
| [`claude-md-improver`](skills/agents-skills/claude-md-improver) | 90.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management/skills/claude-md-improver) | Audit and improve CLAUDE.md files in repositories. Use when user asks to check, audit, update, improve, or fix CLAUDE.md |
| [`build-mcp-server`](skills/agents-skills/build-mcp-server) | 89.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcp-server) | This skill should be used when the user asks to "build an MCP server", "create an MCP", "make an MCP integration", "wrap |
| [`build-mcp-app`](skills/agents-skills/build-mcp-app) | 88.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcp-app) | This skill should be used when the user wants to build an "MCP app", add "interactive UI" or "widgets" to an MCP server, |
| [`build-mcpb`](skills/agents-skills/build-mcpb) | 87.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcpb) | This skill should be used when the user wants to "package an MCP server", "bundle an MCP", "make an MCPB", "ship a local |
| [`context7-cli`](skills/agents-skills/context7-cli) | 86.7 | [upstash/context7](https://github.com/upstash/context7/tree/master/skills/context7-cli) | Use the ctx7 CLI to fetch library documentation and configure Context7 MCP. Activate when the user mentions "ctx7" or "c |
| [`agent-designer`](skills/agents-skills/agent-designer) | 77.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/engineering/skills/agent-designer) | Design multi-agent systems (supervisor, swarm, pipeline) and tool schemas; find bottlenecks in run logs. Use whenever ag |

</details>

<details><summary><b>Engineering Workflow</b> — 40 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`systematic-debugging`](skills/engineering/systematic-debugging) | 100.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](skills/engineering/test-driven-development) | 98.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) | Use when implementing any feature or bugfix, before writing implementation code |
| [`brainstorming`](skills/engineering/brainstorming) | 96.4 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/brainstorming) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying beh |
| [`code-review-and-quality`](skills/engineering/code-review-and-quality) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/code-review-and-quality) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another age |
| [`debugging-and-error-recovery`](skills/engineering/debugging-and-error-recovery) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/debugging-and-error-recovery) | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavi |
| [`doubt-driven-development`](skills/engineering/doubt-driven-development) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/doubt-driven-development) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assu |
| [`git-workflow-and-versioning`](skills/engineering/git-workflow-and-versioning) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/git-workflow-and-versioning) | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, |
| [`incremental-implementation`](skills/engineering/incremental-implementation) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/incremental-implementation) | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more |
| [`performance-optimization`](skills/engineering/performance-optimization) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/performance-optimization) | Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements ex |
| [`shipping-and-launch`](skills/engineering/shipping-and-launch) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/shipping-and-launch) | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place befor |
| [`codebase-design`](skills/engineering/codebase-design) | 95.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find de |
| [`diagnosing-bugs`](skills/engineering/diagnosing-bugs) | 95.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports som |
| [`receiving-code-review`](skills/engineering/receiving-code-review) | 95.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or techni |
| [`constraint-driven-development`](skills/engineering/constraint-driven-development) | 94.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/constraint-driven-development) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on w |
| [`idea-refine`](skills/engineering/idea-refine) | 94.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/idea-refine) | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea |
| [`webapp-testing`](skills/engineering/webapp-testing) | 94.5 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functional |
| [`verification-before-completion`](skills/engineering/verification-before-completion) | 94.2 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verifi |
| [`pr`](skills/engineering/pr) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) | Use when writing a PR body. |
| [`prototype`](skills/engineering/prototype) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype) | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model o |
| [`triage`](skills/engineering/triage) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/triage) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write age |
| [`wizard`](skills/engineering/wizard) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/wizard) | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infras |
| [`using-git-worktrees`](skills/engineering/using-git-worktrees) | 92.6 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - en |
| [`tdd`](skills/engineering/tdd) | 92.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor" |
| [`wayfinder`](skills/engineering/wayfinder) | 92.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/wayfinder) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue track |
| [`hook-development`](skills/engineering/hook-development) | 91.7 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/hook-development) | This skill should be used when the user asks to "create a hook", "add a PreToolUse/PostToolUse/Stop hook", "validate too |
| [`writing-plans`](skills/engineering/writing-plans) | 91.2 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/writing-plans) | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`executing-plans`](skills/engineering/executing-plans) | 91.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/executing-plans) | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose  |
| [`api-and-interface-design`](skills/engineering/api-and-interface-design) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/api-and-interface-design) | Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when cr |
| [`browser-testing-with-devtools`](skills/engineering/browser-testing-with-devtools) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/browser-testing-with-devtools) | Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when |
| [`code-simplification`](skills/engineering/code-simplification) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/code-simplification) | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is |
| [`deprecation-and-migration`](skills/engineering/deprecation-and-migration) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/deprecation-and-migration) | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one i |
| [`documentation-and-adrs`](skills/engineering/documentation-and-adrs) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/documentation-and-adrs) | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you |
| [`source-driven-development`](skills/engineering/source-driven-development) | 90.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/source-driven-development) | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the off |
| [`planning-with-files`](skills/engineering/planning-with-files) | 90.4 | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files/tree/master/skills/planning-with-files) | Persistent file-based planning for multi-step AI-agent work. Keeps task_plan.md, findings.md, and progress.md on disk; l |
| [`find-docs`](skills/engineering/find-docs) | 89.9 | [upstash/context7](https://github.com/upstash/context7/tree/master/skills/find-docs) | Retrieves up-to-date documentation, API references, and code examples for any developer technology. Use this skill whene |
| [`ponytail`](skills/engineering/ponytail) | 87.5 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/main/skills/ponytail) | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read.  |
| [`to-spec`](skills/engineering/to-spec) | 87.2 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of w |
| [`ponytail-review`](skills/engineering/ponytail-review) | 83.5 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/main/skills/ponytail-review) | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fa |
| [`handoff`](skills/engineering/handoff) | 75.8 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Compact the current conversation into a handoff document for another agent to pick up. |
| [`grill-me`](skills/engineering/grill-me) | 75.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | A relentless interview to sharpen a plan or design. |

</details>

<details><summary><b>Media, Video & Audio</b> — 21 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`slack-gif-creator`](skills/media/slack-gif-creator) | 97.7 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator) | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and anim |
| [`video`](skills/media/video) | 93.9 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/video) | When the user wants to create video with AI tools or code, or asks which approach to use (screen recording, AI avatar, g |
| [`video-editing`](skills/media/video-editing) | 86.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/video-editing) | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from |
| [`videodb`](skills/media/videodb) | 86.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/videodb) | Ingest, index, search, edit, and monitor video and audio with the VideoDB Python SDK — upload from files, URLs, or RTSP  |
| [`imagegen`](skills/media/imagegen) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/imagegen) | Use when the user asks to generate or edit images via the OpenAI Image API (for example: generate image, edit/inpaint/ma |
| [`luma-imagegen`](skills/media/luma-imagegen) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/luma-imagegen) | Use when the user asks to generate images via the Luma AI API (Dream Machine / Photon); collects a prompt and options in |
| [`sora`](skills/media/sora) | 84.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/video/sora) | Use when the user asks to generate, remix, poll, list, download, or delete Sora videos via OpenAI\u2019s video API using |
| [`manim-video`](skills/media/manim-video) | 83.7 | [browser-use/video-use](https://github.com/browser-use/video-use/tree/main/skills/manim-video) | Production pipeline for mathematical and technical animations using Manim Community Edition. Creates 3Blue1Brown-style e |
| [`rea-video`](skills/media/rea-video) | 83.7 | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video/tree/main/skills/rea-video) | 逆向拆解一条视频是怎么做出来的——逐镜头判断实拍 / 影视片段 / AI 生成 / 3D 渲染 / 2D 动画 / 定格动画 / 代码模板渲染 / 录屏截图 / 静态图推拉 / 静帧，以及实拍是否经过 AI 加工（换脸、对口型、风格化），标 |
| [`brag`](skills/media/brag) | 83.2 | [latent-spaces/brag](https://github.com/latent-spaces/brag/tree/main/skills/brag) | Turn the current project website into a short, polished, shareable launch video using Hyperframes. Use when someone says |
| [`transcribe`](skills/media/transcribe) | 82.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/media/transcribe) | Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe spe |
| [`remotion-motion-graphics`](skills/media/remotion-motion-graphics) | 81.4 | [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill/tree/main/remotion-motion-graphics) | Create and edit professional motion graphics videos with Remotion (React-based video). Use this skill EVERY time the use |
| [`tasteforge-video`](skills/media/tasteforge-video) | 81.4 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/tasteforge-video) | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style |
| [`javascript-animation`](skills/media/javascript-animation) | 81.1 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills/tree/master/skills/javascript-animation) | This skill should be used when the user asks to "draw every frame in JavaScript", "make an animation with no image asset |
| [`baoyu-image-gen`](skills/media/baoyu-image-gen) | 80.5 | [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-image-gen) | AI image generation with OpenAI GPT Image 2.5, Azure OpenAI, Google, OpenRouter, DashScope, Z.AI GLM-Image, MiniMax, Jim |
| [`repo-launch-video`](skills/media/repo-launch-video) | 80.1 | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills/tree/master/skills/repo-launch-video) | Make a short launch or release video for a software project from its own repository. Reads the README, package manifest, |
| [`video-shotcraft`](skills/media/video-shotcraft) | 78.5 | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft/tree/main/.) | Create cinematic product videos from frontend projects or webpages with Remotion, real page captures, shot cards, the In |
| [`video-use`](skills/media/video-use) | 77.7 | [browser-use/video-use](https://github.com/browser-use/video-use/tree/main/.) | Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking  |
| [`cinematic-film`](skills/media/cinematic-film) | 74.8 | [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill/tree/main/skills/cinematic-film) | Makes narrated cinematic films entirely from code, on any subject. One continuous camera glides over one designed world  |
| [`autoclip`](skills/media/autoclip) | 74.0 | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip/tree/main/skills/autoclip) | 用 AutoClip 把一条 YouTube / B 站链接，或本地长视频（讲座、访谈、播客、课程），做成各平台成片、封面、发布文案和 ZIP 发布包。 当用户要「出片」「做封面」「写发布文案」「打包发布」「从这个链接做短视频」时使用。 只 |
| [`ffmpeg-skill`](skills/media/ffmpeg-skill) | 72.9 | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/main/skills/ffmpeg-skill) | Edits video and sound with one command that checks its own result - cut, join, crossfade, resize, vertical 9:16 that fol |

</details>

<details><summary><b>Game Development</b> — 10 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`ai-behavior-trees-utility-ai`](skills/gamedev/ai-behavior-trees-utility-ai) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/ai-behavior-trees-utility-ai) | Engine-neutral behavior tree and utility AI code for NPCs in any language: Blackboard, reactive composites, decorators a |
| [`performance-optimization`](skills/gamedev/performance-optimization) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/performance-optimization) | Finds and fixes game frame-rate problems by measurement in Godot, Unity, Unreal or Roblox: CPU- vs GPU-bound, then the b |
| [`godot-multiplayer`](skills/gamedev/godot-multiplayer) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-multiplayer) | Godot 4 high-level multiplayer: ENet host and join, @rpc with rpc_id(), MultiplayerSpawner and MultiplayerSynchronizer,  |
| [`godot-nodes-scenes`](skills/gamedev/godot-nodes-scenes) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-nodes-scenes) | Godot 4 scene-tree structure: reusable .tscn scenes, instantiate(), autoloads and a checker for broken res:// paths and  |
| [`godot-signals-groups`](skills/gamedev/godot-signals-groups) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-signals-groups) | Godot 4 signals and node groups: typed signals, connect() with Callables, one-shot and deferred connections, event-bus a |
| [`phaser-arcade-physics`](skills/gamedev/phaser-arcade-physics) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/web-engines/phaser-arcade-physics) | Phaser 4 Arcade Physics movement and collision: bodies, velocity, gravity, colliders vs overlaps, groups and bullet pool |
| [`phaser-core`](skills/gamedev/phaser-core) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/web-engines/phaser-core) | Sets up and debugs Phaser 4 games (and pinned Phaser 3.90): Game config, Scene lifecycle, the loader, scene transitions  |
| [`pixijs-rendering`](skills/gamedev/pixijs-rendering) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/web-engines/pixijs-rendering) | Builds and debugs 2D browser game rendering with PixiJS v8: async init, Assets loading, the Container and Sprite scene g |
| [`threejs-gltf-loading`](skills/gamedev/threejs-gltf-loading) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/web-engines/threejs-gltf-loading) | Loads glTF/GLB models into three.js r188 and plays their animations: GLTFLoader, DRACO, Meshopt and KTX2 decoders, Anima |
| [`threejs-materials-lighting`](skills/gamedev/threejs-materials-lighting) | 86.4 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/web-engines/threejs-materials-lighting) | Lights and shades three.js r188 scenes: standard, physical and unlit materials, lights, shadows, HDR environment lightin |

</details>

<details><summary><b>Robotics & Hardware</b> — 10 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`embedded-systems`](skills/robotics/embedded-systems) | 83.5 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/embedded-systems) | Use when developing firmware for microcontrollers, implementing RTOS applications, or optimizing power consumption. Invo |
| [`pylabrobot`](skills/robotics/pylabrobot) | 82.0 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/pylabrobot) | Laboratory automation toolkit for controlling liquid handlers, plate readers, pumps, heater shakers, incubators, centrif |
| [`embedded-iot-mentor`](skills/robotics/embedded-iot-mentor) | 79.8 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/embedded-iot-mentor) | Use for any embedded or IoT hardware project (ESP32, STM32, Arduino, Pico, firmware, PCB, MQTT, Home Assistant, sensor d |
| [`mujoco`](skills/robotics/mujoco) | 76.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/mujoco) | MuJoCo physics simulation for robotics: writing and debugging MJCF models, importing URDF, simulating, controlling and r |
| [`robot-reinforcement-learning`](skills/robotics/robot-reinforcement-learning) | 76.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/robot-reinforcement-learning) | Reinforcement learning for robots: when RL beats imitation or classical control, MDP design (observations, action spaces |
| [`imitation-learning`](skills/robotics/imitation-learning) | 75.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/imitation-learning) | Practical imitation learning (learning from demonstration) for robot manipulation: deciding whether IL fits, designing d |
| [`lerobot`](skills/robotics/lerobot) | 74.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/lerobot) | Hugging Face LeRobot end to end: install, hardware bring-up, dataset recording, training, and deploying robot learning p |
| [`robot-data-quality`](skills/robotics/robot-data-quality) | 74.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/robot-data-quality) | Judge and improve the quality of robot-learning datasets (teleoperated demonstrations, episodes) and use forge, the Robo |
| [`trial-evaluation`](skills/robotics/trial-evaluation) | 73.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/trial-evaluation) | How to decide whether a robot program works, or whether a change helped, without fooling yourself: choose the trial budg |
| [`physical-safety-protocol`](skills/robotics/physical-safety-protocol) | 72.9 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/physical-safety-protocol) | How a coding agent behaves around real robot hardware: asking for consent before each motion, previewing a motion and qu |

</details>

<details><summary><b>Productivity & Knowledge</b> — 12 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`context-engineering`](skills/productivity/context-engineering) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/context-engineering) | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching betwe |
| [`planning-and-task-breakdown`](skills/productivity/planning-and-task-breakdown) | 95.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/planning-and-task-breakdown) | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable |
| [`dispatching-parallel-agents`](skills/productivity/dispatching-parallel-agents) | 95.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/dispatching-parallel-agents) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`using-agent-skills`](skills/productivity/using-agent-skills) | 94.9 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/using-agent-skills) | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow appl |
| [`json-canvas`](skills/productivity/json-canvas) | 91.5 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/json-canvas) | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas fi |
| [`using-superpowers`](skills/productivity/using-superpowers) | 91.0 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/using-superpowers) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY respo |
| [`i-have-adhd`](skills/productivity/i-have-adhd) | 90.0 | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/main/skills/i-have-adhd) | Shape output for a reader with ADHD: lead with the next action, number multi-step work, restate state across turns, supp |
| [`task-coordination-strategies`](skills/productivity/task-coordination-strategies) | 89.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/agent-teams/skills/task-coordination-strategies) | Decompose complex tasks, design dependency graphs, and coordinate multi-agent work with proper task descriptions and wor |
| [`caveman-compress`](skills/productivity/caveman-compress) | 88.4 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman-compress) | Compress a memory file such as CLAUDE.md or a todo list into caveman format to save input tokens, keeping a readable bac |
| [`obsidian-bases`](skills/productivity/obsidian-bases) | 87.5 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases) | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base f |
| [`obsidian-markdown`](skills/productivity/obsidian-markdown) | 87.5 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown) | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syn |
| [`caveman`](skills/productivity/caveman) | 82.0 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like c |

</details>
