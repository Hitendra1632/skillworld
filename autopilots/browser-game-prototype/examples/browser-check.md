# Browser check

Not run. Phaser is not installed on the machine that made this example, and nothing was downloaded to get it. So console errors, the win and lose screens and keyboard movement are untested. Treat them as not passed.

To run it: `python3 -m http.server` in this folder, then a Playwright script that collects console and page errors, presses the arrow keys and reads `window.__game.run`.
