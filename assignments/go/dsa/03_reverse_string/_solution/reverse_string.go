package main

func reverseString(s string) string {
	runes := []rune(s)
	left := 0
	right := len(runes) - 1
	for left < right {
		tmp := runes[left]
		runes[left] = runes[right]
		runes[right] = tmp
		left++
		right--
	}
	return string(runes)
}
