Implement `twoSumSorted(nums []int, target int) []int` in `two_sum_sorted.go` to return `[]int{i, j}` (0-based, `i < j`) with `nums[i] + nums[j] == target`, or `[]int{-1, -1}` if no pair works.

1. Set `left = 0` and `right = len(nums) - 1`.
2. While `left < right`, compute `sum = nums[left] + nums[right]`.
3. If `sum == target`, return `[]int{left, right}`.
4. If `sum < target`, do `left++`; if `sum > target`, do `right--`.
5. Return `[]int{-1, -1}` when the pointers meet.
6. Run `ducky test`.

Example: `twoSumSorted([]int{2, 7, 11, 15}, 9)` returns `[]int{0, 1}` because `2 + 7 == 9`.

Trap: indices are 0-based, so return `{0, 1}` here - a 1-based `{1, 2}` fails even though the pair is right.
