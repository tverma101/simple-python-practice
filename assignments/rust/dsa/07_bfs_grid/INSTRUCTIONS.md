Implement `pub fn shortest_path(grid: &[&str], sr: i32, sc: i32, tr: i32, tc: i32) -> i32` in `bfs_grid.rs` returning the fewest moves from start to target, or `-1`.

`grid` rows have equal length; `'#'` is a wall, any other char is open. Coordinates are 0-based `(row, col)`; moves are up/down/left/right only.

1. Return `-1` if `grid` is empty, either position is out of bounds, or either is on `'#'`.
2. Return `0` if start equals target.
3. Enqueue `(sr, sc, 0)` in a queue and mark the start visited.
4. Dequeue a cell; try its four neighbours, skipping out-of-bounds, wall, and visited cells.
5. If a neighbour is the target, return its distance + 1; otherwise mark it visited when enqueueing it with distance + 1.
6. Return `-1` when the queue empties, then run `ducky test`.

Example: on an open 3x3 grid of `"..."` rows, `shortest_path(grid, 0, 0, 2, 2)` returns `4`.

Trap: returning `0` for start equals target before step 1 wrongly accepts an empty grid or a walled start.
