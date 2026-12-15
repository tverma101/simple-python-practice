Implement `bubbleSort(arr: number[]): number[]` in `sortingBasics.ts`, returning a new ascending array sorted by bubble sort. Handle empty, single-element, duplicate, and negative values.

1. Copy `arr` with `arr.slice()`; work only on the copy.
2. For each pass, compare adjacent pairs in the copy.
3. Swap a pair when the left value is greater than the right value.
4. Shorten each next pass by one, since the largest remaining value has bubbled to the end.
5. Return the copy, then run `ducky test`.

Example: `bubbleSort([5, 2, 9, 1, 7])` returns `[1, 2, 5, 7, 9]`.

Trap: sorting `arr` itself fails the not-modified test - the test checks `arr` is unchanged and the result is a different array.
