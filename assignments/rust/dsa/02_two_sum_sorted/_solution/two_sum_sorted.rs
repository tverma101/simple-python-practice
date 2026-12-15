pub fn two_sum_sorted(nums: &[i32], target: i32) -> (i32, i32) {
    let mut left: i32 = 0;
    let mut right: i32 = nums.len() as i32 - 1;
    while left < right {
        let total = nums[left as usize] + nums[right as usize];
        if total == target {
            return (left, right);
        } else if total < target {
            left += 1;
        } else {
            right -= 1;
        }
    }
    (-1, -1)
}
