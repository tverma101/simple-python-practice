Implement `pub fn binary_search(arr: &[i32], target: i32) -> i32` in `binary_search.rs` to return the index of `target` in the sorted slice, or `-1` if absent.

1. Set `lo = 0` and `hi = arr.len() as i32 - 1`.
2. While `lo <= hi`, compute `mid = (lo + hi) / 2`.
3. If `arr[mid as usize] == target`, return `mid`.
4. Else if `arr[mid as usize] < target`, set `lo = mid + 1`; otherwise set `hi = mid - 1`.
5. Return `-1` when the loop ends.
6. Run `ducky test`.

Example: `binary_search(&[1, 3, 5, 7, 9], 5)` returns `2`; target `4` returns `-1`.

Trap: `lo = mid` without the `+ 1` can loop forever when `lo == hi` — always move past `mid`.
