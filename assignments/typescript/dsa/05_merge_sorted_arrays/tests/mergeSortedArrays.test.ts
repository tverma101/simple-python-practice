const { mergeSorted } = require('../mergeSortedArrays.ts');

test('interleaved', () => { assertEq([1, 2, 3, 4, 5, 6], mergeSorted([1, 3, 5], [2, 4, 6])); });
test('one list entirely smaller', () => {
  assertEq([1, 2, 10, 20, 30], mergeSorted([1, 2], [10, 20, 30]));
  assertEq([1, 2, 10, 20], mergeSorted([10, 20], [1, 2]));
});
test('empty inputs', () => {
  assertEq([], mergeSorted([], []));
  assertEq([1, 2], mergeSorted([1, 2], []));
  assertEq([3, 4], mergeSorted([], [3, 4]));
});
test('duplicates and negatives', () => {
  assertEq([1, 2, 2, 2, 3], mergeSorted([1, 2, 2], [2, 3]));
  assertEq([-5, -1, 0, 1, 5], mergeSorted([-5, 0, 5], [-1, 1]));
});
test('inputs not modified', () => {
  const a: number[] = [1, 3];
  const b: number[] = [2, 4];
  mergeSorted(a, b);
  assertEq([1, 3], a);
  assertEq([2, 4], b);
});
