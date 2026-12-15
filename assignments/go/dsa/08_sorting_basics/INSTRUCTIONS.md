Implement `bubbleSort(arr []int) []int` in `sorting_basics.go` returning a new ascending `[]int` sorted by bubble sort. Do not use `sort.Ints`. Handle empty, single-element, duplicate, and negative values.

1. Copy `arr` with `result := make([]int, len(arr))` and `copy(result, arr)`; work only on the copy.
2. For each pass, compare adjacent pairs in the copy.
3. Swap a pair when the left value is greater than the right value.
4. Shorten each next pass by one, since the largest remaining value has bubbled to the end.
5. Return the copy.
6. Run `ducky test`.

Example: `bubbleSort([]int{5, 2, 9, 1, 7})` returns `[]int{1, 2, 5, 7, 9}`.

Trap: sorting `arr` itself fails the not-modified test - the test checks `arr` is unchanged and the result is a different slice.
