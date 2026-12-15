# Two Sum Sorted

## Goal

Find two different positions in a **sorted** list whose values add up to a target, using two pointers moving inward.

## Signature

```python
def two_sum_sorted(nums, target):
```

## Examples

- `two_sum_sorted([2, 7, 11, 15], 9)` returns `(0, 1)` because `2 + 7 == 9`
- `two_sum_sorted([2, 7, 11, 15], 26)` returns `(2, 3)`
- `two_sum_sorted([1, 2, 3], 100)` returns `(-1, -1)` (no pair works)

## Constraints

- `nums` is sorted in ascending order. You may rely on this.
- Indices are **0-based**, and the returned pair must satisfy `i < j`.
- Return `(-1, -1)` when no pair adds up to `target`.
- Use two pointers (one at each end) instead of nested loops.

## Hints

- Start with `left` at the first element and `right` at the last.
- If their sum is too small, move `left` right; if too big, move `right` left.
- Stop when the pointers meet; then there is no solution.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
