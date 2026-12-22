// Game rules with no Phaser import, so they can be tested with Node.
(function (root) {
  var GOAL = 10, LIVES = 3, TIME = 60;
  function create() { return { score: 0, lives: LIVES, timeLeft: TIME, state: 'playing' }; }
  function catchLantern(g) {
    if (g.state !== 'playing') return g;
    g.score += 1;
    if (g.score >= GOAL) g.state = 'won';
    return g;
  }
  function hitRock(g) {
    if (g.state !== 'playing') return g;
    g.lives -= 1;
    if (g.lives <= 0) g.state = 'lost';
    return g;
  }
  function tick(g, seconds) {
    if (g.state !== 'playing') return g;
    g.timeLeft = Math.max(0, g.timeLeft - seconds);
    if (g.timeLeft === 0) g.state = 'lost';
    return g;
  }
  var api = { create: create, catchLantern: catchLantern, hitRock: hitRock, tick: tick };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.Rules = api;
})(typeof window !== 'undefined' ? window : this);
