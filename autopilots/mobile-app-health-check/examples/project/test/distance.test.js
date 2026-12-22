const test = require('node:test');
const assert = require('node:assert');
const { totalDistanceKm } = require('../src/distance');
test('empty list is zero', () => {
  assert.strictEqual(totalDistanceKm([]), 0);
});
test('counts the first walk', () => {
  assert.strictEqual(totalDistanceKm([{ km: 2 }, { km: 3 }]), 5);
});
