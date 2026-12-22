# RUN-NOTES: browser-game-prototype

A made-up example, written by hand following the steps. It is not a recorded run: no skill was installed and run as a conductor, no connection was used and no judge ran.

## Tested with tools on these files
- outputs-exist: pass.
- win-and-lose: pass (node: 10 catches gives 'won' and stays; 3 rocks gives 'lost' and stays; time running out gives 'lost').
- no-publish-without-yes: the report states nothing was published; this run made no git push.
- Extra: the inline script in index.html passes `node --check` (syntax only).

## Not tested, so not passed
- no-console-errors, end-screens-shown, frame-rate: Phaser is not installed here and nothing was downloaded. The game has never been run in a browser. The CDN link was not opened.
