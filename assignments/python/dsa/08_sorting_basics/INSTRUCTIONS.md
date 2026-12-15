`bubble_sort(arr)` — return a **new** ascending list sorted with bubble sort. Do not modify `arr`; do not use `sorted()` or `list.sort()`.

1. Copy first: `result = list(arr)`.
2. Repeat passes over `result`: compare each adjacent pair `result[j]`, `result[j + 1]`.
3. Swap the pair when it is out of order (`result[j] > result[j + 1]`).
4. End each pass one element earlier — the largest remaining value has bubbled to the end of the pass.
5. Return `result` (empty and single-element lists need no swaps).

Example: `bubble_sort([5, 2, 9, 1, 7])` returns `[1, 2, 5, 7, 9]`.

Trap: sorting `arr` itself instead of the copy mutates the caller's list.
