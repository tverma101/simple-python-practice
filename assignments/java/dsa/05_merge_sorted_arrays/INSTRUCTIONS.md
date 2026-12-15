Implement `public static int[] MergeSortedArrays.mergeSorted(int[] a, int[] b)` returning a new ascending `int[]`.

Both inputs are sorted ascending and may be empty. Do not modify them.

1. Create `result` of length `a.length + b.length`; start indices `i = j = k = 0`.
2. While both arrays have elements left, copy the smaller front element to `result[k++]` and advance that array's index.
3. Copy any leftover elements from `a`.
4. Copy any leftover elements from `b`.
5. Return `result`.

Example: `mergeSorted(new int[]{1, 3, 5}, new int[]{2, 4, 6})` returns `{1, 2, 3, 4, 5, 6}`.

Trap: skipping step 3 or 4 drops the tail when one array empties first, e.g. `{1, 2}` merged with `{10, 20, 30}`.

Run: `ducky test`
