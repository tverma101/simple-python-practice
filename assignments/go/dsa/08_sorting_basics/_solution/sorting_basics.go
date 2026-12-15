package main

func bubbleSort(arr []int) []int {
	result := make([]int, len(arr))
	copy(result, arr)
	n := len(result)
	for i := 0; i < n; i++ {
		swapped := false
		for j := 0; j < n-1-i; j++ {
			if result[j] > result[j+1] {
				tmp := result[j]
				result[j] = result[j+1]
				result[j+1] = tmp
				swapped = true
			}
		}
		if !swapped {
			break
		}
	}
	return result
}
