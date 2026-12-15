package main

func twoSumSorted(nums []int, target int) []int {
	left := 0
	right := len(nums) - 1
	for left < right {
		total := nums[left] + nums[right]
		if total == target {
			return []int{left, right}
		} else if total < target {
			left++
		} else {
			right--
		}
	}
	return []int{-1, -1}
}
