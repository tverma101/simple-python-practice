Implement `binarySearch(arr []int, target int) int` in `binary_search.go` to return the index of `target` in the sorted array `arr`, or `-1` if it is absent.

1. Set `lo = 0` and `hi = len(arr) - 1`.
2. While `lo <= hi`, compute `mid = (lo + hi) / 2`.
3. If `arr[mid] == target`, return `mid`.
4. Else if `arr[mid] < target`, set `lo = mid + 1`; otherwise set `hi = mid - 1`.
5. Return `-1` when the loop ends without a match.
6. Run `ducky test`.

Example: `binarySearch([]int{1, 3, 5, 7, 9}, 5)` returns `2`; target `4` returns `-1`.

Trap: `lo = mid` without the `+ 1` can loop forever when `lo == hi` - always move past `mid` so the range shrinks.
