Implement `pub fn two_sum_sorted(nums: &[i32], target: i32) -> (i32, i32)` in `two_sum_sorted.rs` to return `(i, j)` 0-based with `i < j` and `nums[i] + nums[j] == target`, or `(-1, -1)` if none.

1. Set `left = 0` and `right = nums.len() as i32 - 1`.
2. While `left < right`, compute `sum = nums[left as usize] + nums[right as usize]`.
3. If `sum == target`, return `(left, right)`.
4. If `sum < target`, do `left += 1`; if `sum > target`, do `right -= 1`.
5. Return `(-1, -1)` when the pointers meet.
6. Run `ducky test`.

Example: `two_sum_sorted(&[2, 7, 11, 15], 9)` returns `(0, 1)` because `2 + 7 == 9`.

Trap: indices are 0-based, so `(0, 1)` is correct here — a 1-based `(1, 2)` fails.
