binary_search(arr, target) returns the index of target in sorted arr, or -1 if absent.

1. Set `lo = 0` and `hi = len(arr) - 1` (both bounds inclusive).
2. While `lo <= hi`, set `mid = (lo + hi) // 2`.
3. If `arr[mid] == target`, return `mid`.
4. If `arr[mid] < target`, set `lo = mid + 1`.
5. Otherwise set `hi = mid - 1`.
6. Return `-1` when `lo > hi`.

Example: `binary_search([1, 3, 5, 7, 9], 7)` — mid 2 is 5 < 7, so `lo = 3`; mid 3 is 7, return `3`. `binary_search([1, 3, 5, 7, 9], 4)` returns `-1`.

Trap: using `lo = mid` or `hi = mid` never shrinks the range and loops forever — always step past `mid`. The list must be sorted; with duplicates, any matching index is fine.

Run: `ducky test` (or `python -m pytest tests/`).
