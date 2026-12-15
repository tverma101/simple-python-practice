# Merge Sorted Arrays

## Goal

Merge two **sorted** lists into one new sorted list, like the merge step of merge sort.

## Signature

```python
def merge_sorted(a, b):
```

## Examples

- `merge_sorted([1, 3, 5], [2, 4, 6])` returns `[1, 2, 3, 4, 5, 6]`
- `merge_sorted([1, 2], [])` returns `[1, 2]`
- `merge_sorted([-5, 0, 5], [-1, 1])` returns `[-5, -1, 0, 1, 5]`

## Constraints

- Both `a` and `b` are sorted in ascending order. You may rely on this.
- Return a **new** list; do not modify `a` or `b`.
- Either input may be empty.
- Walk both lists with two indices, always taking the smaller front element.

## Hints

- Keep one index per list. Compare the two front elements and take the smaller.
- When one list runs out, append whatever remains of the other list.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
