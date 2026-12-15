Implement `pub fn merge_sorted(a: &[i32], b: &[i32]) -> Vec<i32>` in `merge_sorted_arrays.rs` returning a new ascending `Vec`. Both inputs are sorted ascending and may be empty; do not modify them.

1. Start indices `i = j = 0` and an empty result `Vec`.
2. While both slices have elements left, push the smaller front element and advance that index.
3. Push any leftover elements from `a`, then any from `b`.
4. Return the result.
5. Run `ducky test`.

Example: `merge_sorted(&[1, 3, 5], &[2, 4, 6])` returns `vec![1, 2, 3, 4, 5, 6]`.

Trap: skipping a leftover copy drops the tail when one slice empties first, e.g. `&[1, 2]` merged with `&[10, 20, 30]`.
