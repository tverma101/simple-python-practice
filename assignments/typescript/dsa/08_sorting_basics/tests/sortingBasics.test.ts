const { bubbleSort } = require('../sortingBasics.ts');

test('shuffled array', () => { assertEq([1, 2, 5, 7, 9], bubbleSort([5, 2, 9, 1, 7])); });
test('already sorted and reversed', () => {
  assertEq([1, 2, 3], bubbleSort([1, 2, 3]));
  assertEq([1, 2, 3], bubbleSort([3, 2, 1]));
});
test('empty and single', () => {
  assertEq([], bubbleSort([]));
  assertEq([42], bubbleSort([42]));
});
test('duplicates and negatives', () => { assertEq([-5, -1, 0, 3, 3], bubbleSort([3, -1, 3, 0, -5])); });
test('input not modified', () => {
  const data: number[] = [4, 1, 3];
  const result: number[] = bubbleSort(data);
  assertEq([1, 3, 4], result);
  assertEq([4, 1, 3], data);
  assertFalse(result === data);
});
