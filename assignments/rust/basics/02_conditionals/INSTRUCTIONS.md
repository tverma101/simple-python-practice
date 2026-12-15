Implement `pub fn is_positive(n: i32) -> bool` in `lesson02.rs` so it returns `true` if `n > 0` and `false` otherwise.

1. Open `lesson02.rs` and find `is_positive`.
2. Use an `if n > 0` check.
3. Return `true` in the if branch and `false` otherwise.
4. Run `ducky test`.

Example: `is_positive(5)` returns `true`, `is_positive(-3)` returns `false`, and `is_positive(0)` returns `false`.

Trap: `n >= 0` wrongly accepts `0` — the test for zero expects `false`.
