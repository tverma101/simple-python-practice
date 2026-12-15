In `bfsGrid.js`, implement `shortestPath(grid, sr, sc, tr, tc)` where `grid` is an array of equal-length strings, returning the fewest moves from start to target, or `-1`.

`#` is a wall and any other character is open. Coordinates are 0-based `(row, col)` and moves are up, down, left, and right only.

1. Return `-1` if `grid` is empty, either position is out of bounds, or either is on `#`.
2. Return `0` if start equals target.
3. Enqueue the start cell with distance 0 and mark it visited.
4. Dequeue a cell; try its four neighbours, skipping out-of-bounds, wall, and visited cells.
5. If a neighbour is the target, return its distance plus 1; otherwise mark it visited when enqueueing it with distance plus 1.
6. Return `-1` when the queue empties, then run `ducky test`.

Example: on an open 3x3 grid of `"..."` rows, `shortestPath(grid, 0, 0, 2, 2)` returns `4`.

Trap: returning `0` for start equals target before step 1 wrongly accepts an empty grid or a walled start.
