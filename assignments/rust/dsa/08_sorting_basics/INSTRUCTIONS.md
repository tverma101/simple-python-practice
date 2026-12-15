Implement `pub fn bubble_sort(arr: &[i32]) -> Vec<i32>` in `sorting_basics.rs` returning a new ascending `Vec` sorted by bubble sort. Do not use `sort()`; handle empty, single, duplicate, and negative values.

1. Copy `arr` into a new `Vec` with `arr.to_vec()`; work only on the copy.
2. For each pass, compare adjacent pairs in the copy.
3. Swap a pair when the left value is greater than the right value.
4. Shorten each next pass by one, since the largest remaining value has bubbled to the end.
5. Return the copy, then run `ducky test`.

Example: `bubble_sort(&[5, 2, 9, 1, 7])` returns `vec![1, 2, 5, 7, 9]`.

Trap: you cannot sort `arr` in place through `&[i32]` anyway — sort the copy so the input slice stays unchanged.
