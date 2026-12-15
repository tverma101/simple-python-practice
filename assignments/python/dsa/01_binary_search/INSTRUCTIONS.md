# Binary Search

## Goal

Find a value in a **sorted** list by repeatedly halving the search range.

## Signature

```python
def binary_search(arr, target):
```

## Examples

- `binary_search([1, 3, 5, 7, 9], 5)` returns `2`
- `binary_search([1, 3, 5, 7, 9], 4)` returns `-1` (not present)
- `binary_search([], 5)` returns `-1`

## Constraints

- `arr` is sorted in ascending order. You may rely on this.
- Return the index of `target`, or `-1` if it is not in `arr`.
- If `target` appears more than once, returning any matching index is fine.
- Do not use `list.index()` or linear scan shortcuts: keep two bounds and halve the range each step.

## Hints

- Keep `lo` and `hi` as the inclusive bounds of the range still being searched.
- Look at the middle element each round, then discard the half that cannot contain `target`.
- Stop when the range is empty (`lo > hi`); the value is not present.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
