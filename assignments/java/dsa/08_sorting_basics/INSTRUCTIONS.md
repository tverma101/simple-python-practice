Implement `public static int[] SortingBasics.bubbleSort(int[] arr)` returning a new ascending `int[]` sorted by bubble sort.

Do not use `Arrays.sort`. Handle empty, single-element, duplicate, and negative values.

1. Copy `arr` with `java.util.Arrays.copyOf(arr, arr.length)`; work only on the copy.
2. For each pass, compare adjacent pairs in the copy.
3. Swap a pair when the left value is greater than the right value.
4. Shorten each next pass by one, since the largest remaining value has bubbled to the end.
5. Return the copy.

Example: `bubbleSort(new int[]{5, 2, 9, 1, 7})` returns `{1, 2, 5, 7, 9}`.

Trap: sorting `arr` itself fails the not-modified test — the test checks `arr` is unchanged and the result is a different array.

Run: `ducky test`
