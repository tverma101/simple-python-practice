# Binary Search

## Goal

Find a value in a **sorted** array by repeatedly halving the search range.

## Signature

```java
public static int binarySearch(int[] arr, int target)
```

## Examples

- `binarySearch(new int[]{1, 3, 5, 7, 9}, 5)` returns `2`
- `binarySearch(new int[]{1, 3, 5, 7, 9}, 4)` returns `-1` (not present)
- `binarySearch(new int[]{}, 5)` returns `-1`

## Constraints

- `arr` is sorted in ascending order. You may rely on this.
- Return the index of `target`, or `-1` if it is not in `arr`.
- If `target` appears more than once, returning any matching index is fine.
- Keep two bounds (`lo` and `hi`) and halve the range each step.

## Hints

- Look at the middle element each round, then discard the half that cannot contain `target`.
- Stop when the range is empty (`lo > hi`); the value is not present.

## Running the tests

Run the tests with:

```bash
ducky test
```
