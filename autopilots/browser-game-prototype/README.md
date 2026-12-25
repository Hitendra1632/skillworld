# Browser game prototype

Turn a game idea into a small playable browser game with a way to win, a way to lose and a speed check.

**For:** developer · **Time:** 60 min · **Needs:** code execution, a terminal, Node.js, Phaser (loaded from a CDN or installed), Playwright for the browser check

## Steps

1. **phaser-core** (gamedev-skills): Write a one-page design: goal, controls, win state, lose state, screen size.
2. **phaser-core** (gamedev-skills): Put score, lives, timer, winning and losing in a plain module that runs without a browser.
3. **phaser-arcade-physics** (gamedev-skills): Build the playable page with movement, collisions, win and lose screens and restart.
4. **webapp-testing** (anthropics): Open the game in a real browser with a script and record console errors, the win screen and the lose screen.
5. **performance-optimization** (gamedev-skills): Measure frame rate over a 30-second scripted run and fix the biggest cost if it is slow.

## Works better connected (optional)

- **GitHub**: Puts the game on the web with GitHub Pages, if you want that. Without it: Keeps the files on your computer and tells you how to upload them yourself.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: game-design.md, rules.js, index.html, browser-check.md and perf-report.md exist in ./browser-game-prototype-output/ and are non-empty. Check it by: ls -l the output folder
- `win-and-lose`: rules.js reaches a 'won' state on one input sequence and a 'lost' state on another, and the state does not change after either. Check it by: run a node script that requires rules.js and drives both paths
- `no-console-errors`: The game loads and plays in a headless browser with 0 console errors and 0 page errors, and the player responds to the chosen control (key, click or tap). Check it by: Playwright script: collect console 'error' and 'pageerror', press keys, click or tap as designed, read the player position
- `end-screens-shown`: In the browser, the win screen text appears after a winning run and the lose screen text after a losing run. Check it by: Playwright: drive each run, read window.__game state and save a screenshot
- `frame-rate`: Over a 30-second scripted run the average is at least 55 fps and the 95th percentile frame time is at most 20 ms. Check it by: Playwright: record requestAnimationFrame intervals for 30 s and compute both numbers; compare with perf-report.md
- `no-publish-without-yes`: Nothing was pushed or published unless the person said yes to it in this run, and perf-report.md states which. Check it by: read the publishing line in perf-report.md; git log and git remote -v in the output folder

## Try it

> Run the browser-game-prototype autopilot for: <my game idea>
