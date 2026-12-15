Implement `pub fn process_scores(scores: &[i32]) -> Result<Vec<i32>, String>` in `result_pipeline.rs` using `filter`, `map`, and `collect::<Result<Vec<i32>, String>>()`.

1. Map each score to `Err(format!("negative score: {}", s))` if `s < 0`, otherwise `Ok(s)`.
2. Filter with an adaptor: keep `Ok` values `<= 100` and keep every `Err` so it still propagates.
3. Map each kept `Ok(v)` to `Ok(v * 2)`, leaving `Err` values unchanged.
4. Collect with `collect::<Result<Vec<i32>, String>>()` and return it.
5. Run `ducky test`.

Example: `process_scores(&[10, 150, 20])` returns `Ok(vec![20, 40])`; `process_scores(&[5, -3, 10])` returns `Err("negative score: -3")`.

Trap: filtering out `Err` values hides invalid input — keep errors through the filter so `collect` returns the first one.
