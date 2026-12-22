const test = require('node:test');
const assert = require('node:assert');
const { nextWatering } = require('../src/water');
test('adds days across a month end', () => {
  assert.strictEqual(nextWatering('2026-01-30', 3), '2026-02-02');
});
