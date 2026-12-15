const { binarySearch } = require('../binarySearch.js');

test('finds middle element', () => {
  assertEq(2, binarySearch([1, 3, 5, 7, 9], 5));
});
test('finds first and last', () => {
  assertEq(0, binarySearch([1, 3, 5, 7, 9], 1));
  assertEq(4, binarySearch([1, 3, 5, 7, 9], 9));
});
test('missing returns -1', () => {
  assertEq(-1, binarySearch([1, 3, 5, 7, 9], 4));
  assertEq(-1, binarySearch([1, 3, 5, 7, 9], 0));
  assertEq(-1, binarySearch([1, 3, 5, 7, 9], 10));
});
test('empty and single element', () => {
  assertEq(-1, binarySearch([], 5));
  assertEq(0, binarySearch([42], 42));
  assertEq(-1, binarySearch([42], 7));
});
test('negatives', () => {
  assertEq(1, binarySearch([-10, -3, 0, 4, 9], -3));
  assertEq(4, binarySearch([-10, -3, 0, 4, 9], 9));
});
