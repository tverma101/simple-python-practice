two_sum_sorted(nums, target) returns `(i, j)` with `i < j` and `nums[i] + nums[j] == target`, or `(-1, -1)` if no pair works. `nums` is sorted ascending; indices are 0-based.

1. Set `left = 0` and `right = len(nums) - 1`.
2. While `left < right`, compute `total = nums[left] + nums[right]`.
3. If `total == target`, return `(left, right)`.
4. If `total < target`, do `left += 1`.
5. Otherwise do `right -= 1`.
6. Return `(-1, -1)` when the pointers meet.

Example: `two_sum_sorted([2, 7, 11, 15], 18)` — 2+15=17 < 18, so `left = 1`; 7+15=22 > 18, so `right = 2`; 7+11=18, return `(1, 2)`.

Trap: moving the wrong pointer — a sum that is too small needs a bigger value, so move `left` right; a sum that is too big needs `right` left. Reversing them walks away from the answer.

Run: `ducky test` (or `python -m pytest tests/`).
