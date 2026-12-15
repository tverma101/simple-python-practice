Implement `shortestPath(grid: string[], sr: number, sc: number, tr: number, tc: number): number` in `bfsGrid.ts`, returning the fewest moves from start to target, or `-1`. Rows have equal length; `'#'` is a wall, any other char is open. Coordinates are 0-based `(row, col)`; moves are up, down, left, and right only.

1. Return `-1` if `grid` is empty, either position is out of bounds, or either is on `'#'`.
2. Return `0` if start equals target.
3. Enqueue `(sr, sc, 0)` and mark the start cell visited.
4. Poll a cell; try its four neighbours, skipping out-of-bounds, wall, and visited cells.
5. If a neighbour is the target, return its distance + 1; otherwise mark it visited when enqueueing it with distance + 1.
6. Return `-1` when the queue empties, then run `ducky test`.

Example: on an open 3x3 grid of `"..."` rows, `shortestPath(grid, 0, 0, 2, 2)` returns `4`.

Trap: returning `0` for start equals target before step 1 wrongly accepts an empty grid or a walled start.
