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
