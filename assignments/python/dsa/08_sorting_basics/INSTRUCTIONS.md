# Sorting Basics

## Goal

Sort a list of numbers into ascending order with **bubble sort**: repeatedly swap neighboring out-of-order pairs so the largest values "bubble up" to the end.

## Signature

```python
def bubble_sort(arr):
```

## Examples

- `bubble_sort([5, 2, 9, 1, 7])` returns `[1, 2, 5, 7, 9]`
- `bubble_sort([3, 2, 1])` returns `[1, 2, 3]`
- `bubble_sort([])` returns `[]`

## Constraints

- Return a **new** list; do not modify `arr`.
- Do not use `sorted()` or `list.sort()` — write the nested loops yourself.
- Handle empty and single-element lists, duplicates, and negative numbers.

## Hints

- Work on a copy: `result = list(arr)`.
- Each pass compares adjacent pairs and swaps them when they are out of order.
- After each pass the largest remaining value is in place, so the next pass can stop one element earlier.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
