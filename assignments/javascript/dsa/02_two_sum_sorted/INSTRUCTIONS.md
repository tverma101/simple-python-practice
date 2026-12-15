In `twoSumSorted.js`, implement `twoSumSorted(nums, target)` to return a 2-element array `[i, j]` (0-based, `i < j`) with `nums[i] + nums[j] === target` in the sorted array, or `[-1, -1]` if no pair works.

1. Set `left = 0` and `right = nums.length - 1`.
2. While `left < right`, compute `sum = nums[left] + nums[right]`.
3. If `sum === target`, return `[left, right]`.
4. If `sum < target`, do `left++`; if `sum > target`, do `right--`.
5. Return `[-1, -1]` when the pointers meet.
6. Run `ducky test`.

Example: `twoSumSorted([2, 7, 11, 15], 9)` returns `[0, 1]` because `2 + 7 === 9`.

Trap: indices are 0-based, so return `[0, 1]` here - a 1-based `[1, 2]` fails even though the pair is right.
