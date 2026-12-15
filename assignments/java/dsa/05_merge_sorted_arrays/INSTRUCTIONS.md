# Merge Sorted Arrays

## Goal

Merge two **sorted** arrays into one new sorted array, like the merge step of merge sort.

## Signature

```java
public static int[] mergeSorted(int[] a, int[] b)
```

## Examples

- `mergeSorted(new int[]{1, 3, 5}, new int[]{2, 4, 6})` returns `{1, 2, 3, 4, 5, 6}`
- `mergeSorted(new int[]{1, 2}, new int[]{})` returns `{1, 2}`
- `mergeSorted(new int[]{-5, 0, 5}, new int[]{-1, 1})` returns `{-5, -1, 0, 1, 5}`

## Constraints

- Both `a` and `b` are sorted in ascending order. You may rely on this.
- Return a **new** array; do not modify `a` or `b`.
- Either input may be empty.
- Walk both arrays with two indices, always taking the smaller front element.

## Hints

- Keep one index per array. Compare the two front elements and take the smaller.
- When one array runs out, copy whatever remains of the other array.

## Running the tests

Run the tests with:

```bash
ducky test
```
