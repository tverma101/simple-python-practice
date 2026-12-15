function twoSumSorted(nums: number[], target: number): [number, number] {
  let left: number = 0;
  let right: number = nums.length - 1;
  while (left < right) {
    const total: number = nums[left] + nums[right];
    if (total === target) {
      return [left, right];
    } else if (total < target) {
      left++;
    } else {
      right--;
    }
  }
  return [-1, -1];
}
module.exports = { twoSumSorted };
