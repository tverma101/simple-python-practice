Implement `mergeSorted(a []int, b []int) []int` in `merge_sorted_arrays.go` returning a new ascending `[]int`. Both inputs are sorted ascending and may be empty. Do not modify them.

1. Create `result` with `make([]int, len(a)+len(b))`; start indices `i = j = k = 0`.
2. While both arrays have elements left, copy the smaller front element to `result[k]` and advance that index and `k`.
3. Copy any leftover elements from `a` with a `for` loop.
4. Copy any leftover elements from `b` with a `for` loop.
5. Return `result`.
6. Run `ducky test`.

Example: `mergeSorted([]int{1, 3, 5}, []int{2, 4, 6})` returns `[]int{1, 2, 3, 4, 5, 6}`.

Trap: skipping step 3 or 4 drops the tail when one array empties first, for example `{1, 2}` merged with `{10, 20, 30}`.
