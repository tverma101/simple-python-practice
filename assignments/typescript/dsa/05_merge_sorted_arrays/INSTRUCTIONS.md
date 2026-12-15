Implement `mergeSorted(a: number[], b: number[]): number[]` in `mergeSortedArrays.ts`, returning a new ascending array. Both inputs are sorted ascending, may be empty, and must not be modified.

1. Start an empty `result` array with indices `i = j = 0`.
2. While both arrays have elements left, push the smaller front element and advance that index.
3. Push any leftover elements from `a`.
4. Push any leftover elements from `b`.
5. Return `result`.
6. Run `ducky test`.

Example: `mergeSorted([1, 3, 5], [2, 4, 6])` returns `[1, 2, 3, 4, 5, 6]`.

Trap: skipping step 3 or 4 drops the tail when one array empties first, for example `[1, 2]` merged with `[10, 20, 30]`.
