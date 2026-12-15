# Sorting Basics

## Goal

Sort numbers into ascending order with **bubble sort**: repeatedly swap neighboring out-of-order pairs so the largest values "bubble up" to the end.

## Signature

```java
public static int[] bubbleSort(int[] arr)
```

## Examples

- `bubbleSort(new int[]{5, 2, 9, 1, 7})` returns `{1, 2, 5, 7, 9}`
- `bubbleSort(new int[]{3, 2, 1})` returns `{1, 2, 3}`
- `bubbleSort(new int[]{})` returns `{}`

## Constraints

- Return a **new** array; do not modify `arr`.
- Do not use `Arrays.sort` — write the nested loops yourself.
- Handle empty and single-element arrays, duplicates, and negative numbers.

## Hints

- Work on a copy: `java.util.Arrays.copyOf(arr, arr.length)`.
- Each pass compares adjacent pairs and swaps them when they are out of order.
- After each pass the largest remaining value is in place, so the next pass can stop one element earlier.

## Running the tests

Run the tests with:

```bash
ducky test
```
