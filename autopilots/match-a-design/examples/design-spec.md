Rights: yes, it's my own site

# Design spec: skillworld home page, first screen

- Source: my own built home page, opened from a local server on 127.0.0.1, light theme.
- Captured in headless Chromium at 375, 768 and 1280 px wide, 900 px high.
- Scope: the first screen only (the top 900 px). The full page is 107,994 px tall at 375, 77,622 at 768 and 55,364 at 1280; nothing below the first screen is in this record.
- Stack: skipped, so one HTML file. Must differ: skipped, so nothing.
- Every value below is [measured] unless it says [assumed]. Box = x, y, width, height in px.
- Page background #f7f8fa. Fonts: Fraunces (headline, logo, stat numbers) and Inter (everything else), both already served by the site.

## Elements
The element called navigation is the menu button at 375 and 768, and the left sidebar at 1280.

### 375 px

| name | box | text colour | background | border | font | size / weight / line height / letter spacing | radius | padding | source |
|---|---|---|---|---|---|---|---|---|---|
| header | 0, 0, 375, 65 | #0f1218 | color(srgb 0.968627 0.972549 0.980392 / 0.86) | bottom 1px #e3e6eb, right 0px #0f1218 | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| logo | 70, 19, 137.2, 26 | #0f1218 | none | none | Fraunces | 20.8px / 700 / normal / -0.416px | 0px | 0px | measured |
| header-actions | 238.8, 11.5, 118.3, 41.1 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| navigation | 18, 12, 40, 40 | #0f1218 | #ffffff | 1px #e3e6eb | Arial | 13.3333px / 400 / normal / normal | 12px | 1px 6px | measured |
| eyebrow | 18, 129, 339, 39 | #c0370f | #fde9e3 | none | Inter | 12.48px / 600 / 12.48px / 1.7472px | 99px | 7px 14px | measured |
| headline | 18, 182, 339, 89.6 | #0f1218 | none | none | Fraunces | 40px / 600 / 44.8px / -0.8px | 0px | 0px | measured |
| subtitle | 18, 293.6, 339, 158.4 | #5b6472 | none | none | Inter | 19.2px / 400 / 31.68px / normal | 0px | 0px | measured |
| primary-button | 24.8, 485.9, 137.9, 45 | #ffffff | #cf3f1a | none | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| secondary-button | 174.8, 485.9, 175.4, 45 | #0f1218 | none | 1px #e3e6eb | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| search | 18, 560.9, 339, 63 | #0f1218 | #ffffff | 1px #e3e6eb | Inter | 17.28px / 500 / normal / normal | 18px | 20px 22px 20px 54px | measured |
| chips | 18, 641.9, 339, 115 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| stats | 18, 800.9, 339, 140.2 | #5b6472 | none | none | Inter | 15.2px / 400 / 25.08px / normal | 0px | 0px | measured |

### 768 px

| name | box | text colour | background | border | font | size / weight / line height / letter spacing | radius | padding | source |
|---|---|---|---|---|---|---|---|---|---|
| header | 0, 0, 768, 65 | #0f1218 | color(srgb 0.968627 0.972549 0.980392 / 0.86) | bottom 1px #e3e6eb, right 0px #0f1218 | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| logo | 76, 19, 137.2, 26 | #0f1218 | none | none | Fraunces | 20.8px / 700 / normal / -0.416px | 0px | 0px | measured |
| header-actions | 625.8, 11.5, 118.3, 41.1 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| navigation | 24, 12, 40, 40 | #0f1218 | #ffffff | 1px #e3e6eb | Arial | 13.3333px / 400 / normal / normal | 12px | 1px 6px | measured |
| eyebrow | 195.7, 152, 376.6, 26.5 | #c0370f | #fde9e3 | none | Inter | 12.48px / 600 / 12.48px / 1.7472px | 99px | 7px 14px | measured |
| headline | 24, 192.5, 720, 60.2 | #0f1218 | none | none | Fraunces | 53.76px / 600 / 60.2112px / -1.0752px | 0px | 0px | measured |
| subtitle | 74, 274.7, 620, 95 | #5b6472 | none | none | Inter | 19.2px / 400 / 31.68px / normal | 0px | 0px | measured |
| primary-button | 221.3, 403.7, 137.9, 45 | #ffffff | #cf3f1a | none | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| secondary-button | 371.3, 403.7, 175.4, 45 | #0f1218 | none | 1px #e3e6eb | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| search | 44, 478.7, 680, 63 | #0f1218 | #ffffff | 1px #e3e6eb | Inter | 17.28px / 500 / normal / normal | 18px | 20px 22px 20px 54px | measured |
| chips | 24, 559.7, 720, 33 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| stats | 24, 636.7, 720, 64.1 | #5b6472 | none | none | Inter | 15.2px / 400 / 25.08px / normal | 0px | 0px | measured |

### 1280 px

| name | box | text colour | background | border | font | size / weight / line height / letter spacing | radius | padding | source |
|---|---|---|---|---|---|---|---|---|---|
| header | 0, 0, 1280, 65 | #0f1218 | color(srgb 0.968627 0.972549 0.980392 / 0.86) | bottom 1px #e3e6eb, right 0px #0f1218 | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| logo | 24, 19, 137.2, 26 | #0f1218 | none | none | Fraunces | 20.8px / 700 / normal / -0.416px | 0px | 0px | measured |
| header-actions | 1137.8, 11.5, 118.3, 41.1 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| navigation | 0, 65, 256, 835 | #0f1218 | #ffffff | bottom 0px #0f1218, right 1px #e3e6eb | Inter | 17px / 400 / 28.05px / normal | 0px | 16px 12px 32px | measured |
| eyebrow | 579.7, 152, 376.6, 26.5 | #c0370f | #fde9e3 | none | Inter | 12.48px / 600 / 12.48px / 1.7472px | 99px | 7px 14px | measured |
| headline | 338, 192.5, 860, 164.8 | #0f1218 | none | none | Fraunces | 73.6px / 600 / 82.432px / -1.472px | 0px | 0px | measured |
| subtitle | 458, 379.3, 620, 95 | #5b6472 | none | none | Inter | 19.2px / 400 / 31.68px / normal | 0px | 0px | measured |
| primary-button | 605.3, 508.3, 137.9, 45 | #ffffff | #cf3f1a | none | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| secondary-button | 755.3, 508.3, 175.4, 45 | #0f1218 | none | 1px #e3e6eb | Inter | 15.68px / 600 / normal / normal | 12px | 12px 20px | measured |
| search | 428, 583.3, 680, 63 | #0f1218 | #ffffff | 1px #e3e6eb | Inter | 17.28px / 500 / normal / normal | 18px | 20px 22px 20px 54px | measured |
| chips | 280, 664.3, 976, 33 | #0f1218 | none | none | Inter | 17px / 400 / 28.05px / normal | 0px | 0px | measured |
| stats | 280, 741.3, 976, 64.1 | #5b6472 | none | none | Inter | 15.2px / 400 / 25.08px / normal | 0px | 0px | measured |

## Text
| name | text |
|---|---|
| header | skillworld GitHub |
| logo | skillworld |
| header-actions | GitHub |
| navigation | Autopilots 85 Start and validate 2 NEW Launch and sell 3 NEW Market and grow 3 NEW Get hired 2 NEW Work with data 1 NEW Write and publish 4 NEW Study and teach Design and brand Build software Everyday life, ship mobile apps 3 NEW Run in production Data and ML, law and money, science and research, build games and robots 1 NEW Workflows Skills by topic Install How we rank (1280); menu icon, no text (375, 768) |
| eyebrow | World’s best skills. Updated every day. (shown in capitals) |
| headline | Pick a job. AI does it with you. |
| subtitle | Free, ready-made plans that tell an AI like Claude how to do a whole job. You answer plain questions and get finished files. No coding, and you do not need to know what to type. |
| primary-button | Pick your job |
| secondary-button | Why it is different |
| search | placeholder: What job do you want done? |
| chips | Launch a product Investor update Win a client SEO audit Research paper |
| stats | 85 ready-made jobs 0 code to write 100% free and open |

In headline, "AI does it with you." is italic #cf3f1a, same size and weight as the rest.

## Parts inside elements [measured]
Box, size / weight, text colour, background, border, radius, text. A dash means none.

### 375 px

header-actions:

- A: 239, 11, 74, 41; 15.2px / 500; #5b6472; none; -; 10px; "GitHub"
- BUTTON.iconbtn: 317, 12, 40, 40; 13.3333px / 400; #0f1218; #ffffff; 1px #e3e6eb; 12px
- SPAN.moon: 327, 20, 20, 23; 13.3333px / 400; #0f1218; none; -; -

chips:

- BUTTON.chip: 38, 642, 152, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Launch a product"
- BUTTON.chip: 198, 642, 139, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Investor update"
- BUTTON.chip: 78, 683, 112, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Win a client"
- BUTTON.chip: 198, 683, 99, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "SEO audit"
- BUTTON.chip: 117, 724, 140, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Research paper"

stats:

- DIV: 58, 801, 122, 64; 15.2px / 400; #5b6472; none; -; -
- B: 58, 801, 122, 39; 32px / 600; #0f1218; none; -; -; "85"
- DIV: 223, 801, 94, 64; 15.2px / 400; #5b6472; none; -; -
- B: 223, 801, 94, 39; 32px / 600; #0f1218; none; -; -; "0"
- DIV: 137, 877, 100, 64; 15.2px / 400; #5b6472; none; -; -
- B: 137, 877, 100, 39; 32px / 600; #0f1218; none; -; -; "100%"

### 768 px

header-actions:

- A: 626, 11, 74, 41; 15.2px / 500; #5b6472; none; -; 10px; "GitHub"
- BUTTON.iconbtn: 704, 12, 40, 40; 13.3333px / 400; #0f1218; #ffffff; 1px #e3e6eb; 12px
- SPAN.moon: 714, 20, 20, 23; 13.3333px / 400; #0f1218; none; -; -

chips:

- BUTTON.chip: 46, 560, 152, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Launch a product"
- BUTTON.chip: 207, 560, 139, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Investor update"
- BUTTON.chip: 354, 560, 112, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Win a client"
- BUTTON.chip: 474, 560, 99, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "SEO audit"
- BUTTON.chip: 581, 560, 140, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Research paper"

stats:

- DIV: 182, 637, 122, 64; 15.2px / 400; #5b6472; none; -; -
- B: 182, 637, 122, 39; 32px / 600; #0f1218; none; -; -; "85"
- DIV: 348, 637, 94, 64; 15.2px / 400; #5b6472; none; -; -
- B: 348, 637, 94, 39; 32px / 600; #0f1218; none; -; -; "0"
- DIV: 486, 637, 100, 64; 15.2px / 400; #5b6472; none; -; -
- B: 486, 637, 100, 39; 32px / 600; #0f1218; none; -; -; "100%"

### 1280 px

header-actions:

- A: 1138, 11, 74, 41; 15.2px / 500; #5b6472; none; -; 10px; "GitHub"
- BUTTON.iconbtn: 1216, 12, 40, 40; 13.3333px / 400; #0f1218; #ffffff; 1px #e3e6eb; 12px
- SPAN.moon: 1226, 20, 20, 23; 13.3333px / 400; #0f1218; none; -; -

navigation:

- A.top-link: 12, 83, 231, 34; 14.4px / 600; #0f1218; none; -; 8px
- SPAN: 47, 91, 71, 19; 14.4px / 600; #0f1218; none; -; -; "Autopilots"
- B: 202, 91, 31, 18; 12px / 600; #5b6472; #eef0f4; -; 99px; "85"
- DIV.sub: 30, 119, 213, 495; 17px / 400; #0f1218; none; -; -
- A: 40, 119, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 185, 129, 43, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "2 new"
- A: 40, 153, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 172, 163, 44, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "3 new"
- A: 40, 187, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 181, 197, 44, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "3 new"
- A: 40, 221, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 128, 231, 43, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "2 new"
- A: 40, 255, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 168, 265, 42, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "1 new"
- A: 40, 289, 203, 34; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 184, 299, 44, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "4 new"
- A: 40, 323, 203, 34; 14.4px / 400; #5b6472; none; -; 8px; "Study and teach"
- A: 40, 357, 203, 34; 14.4px / 400; #5b6472; none; -; 8px; "Design and brand"
- A: 40, 391, 203, 34; 14.4px / 400; #5b6472; none; -; 8px; "Build software"
- A: 40, 425, 203, 49; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 189, 442, 44, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "3 new"
- A: 40, 474, 203, 34; 14.4px / 400; #5b6472; none; -; 8px; "Run in production"
- A: 40, 508, 203, 106; 14.4px / 400; #5b6472; none; -; 8px
- EM.navnew: 191, 554, 42, 15; 9.6px / 700; #ffffff; #cf3f1a; -; 99px; "1 new"

chips:

- BUTTON.chip: 430, 664, 152, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Launch a product"
- BUTTON.chip: 591, 664, 139, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Investor update"
- BUTTON.chip: 738, 664, 112, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Win a client"
- BUTTON.chip: 858, 664, 99, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "SEO audit"
- BUTTON.chip: 965, 664, 140, 33; 14.4px / 500; #0f1218; #ffffff; 1px #e3e6eb; 99px; "Research paper"

stats:

- DIV: 566, 741, 122, 64; 15.2px / 400; #5b6472; none; -; -
- B: 566, 741, 122, 39; 32px / 600; #0f1218; none; -; -; "85"
- DIV: 732, 741, 94, 64; 15.2px / 400; #5b6472; none; -; -
- B: 732, 741, 94, 39; 32px / 600; #0f1218; none; -; -; "0"
- DIV: 870, 741, 100, 64; 15.2px / 400; #5b6472; none; -; -
- B: 870, 741, 100, 39; 32px / 600; #0f1218; none; -; -; "100%"

## Not measured
- Icons (logo mark, menu, moon, search, sidebar icons): shape not recorded, only their place [assumed].
- Shadows, header blur, hover, focus and open states, dark theme [assumed].
- Line breaks inside paragraphs follow from font, size and width.
