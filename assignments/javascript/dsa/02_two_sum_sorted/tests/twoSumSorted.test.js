const { twoSumSorted } = require('../twoSumSorted.js');

test('basic pair', () => {
  assertEq([0, 1], twoSumSorted([2, 7, 11, 15], 9));
  assertEq([2, 3], twoSumSorted([2, 7, 11, 15], 26));
});
test('pair at far ends', () => {
  assertEq([0, 4], twoSumSorted([1, 2, 3, 4, 5], 6));
});
test('no solution', () => {
  assertEq([-1, -1], twoSumSorted([1, 2, 3], 100));
  assertEq([-1, -1], twoSumSorted([5, 6, 7], 4));
});
test('empty and single', () => {
  assertEq([-1, -1], twoSumSorted([], 0));
  assertEq([-1, -1], twoSumSorted([5], 5));
});
test('negatives', () => {
  assertEq([0, 2], twoSumSorted([-3, 0, 4, 9], 1));
  assertEq([0, 1], twoSumSorted([-5, -1, 2, 8], -6));
});
