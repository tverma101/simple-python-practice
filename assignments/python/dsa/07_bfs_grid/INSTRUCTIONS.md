`shortest_path(grid, start, target)` — return the fewest 4-direction moves from `start` to `target`: `0` if they are equal, `-1` if unreachable or invalid.

`grid` is a list of equal-length strings; `'#'` is a wall, anything else is open. `start` and `target` are 0-based `(row, col)` tuples.

1. Return `-1` if the grid is empty, or if `start`/`target` is out of bounds or on a wall.
2. Return `0` if `start == target`.
3. Queue `(row, col, distance)` entries, starting with `start` at distance `0`; mark `start` visited.
4. Pop from the front (a list plus a head index works); if it is the target, return its distance.
5. Enqueue each unvisited, in-bounds, non-wall neighbour with `distance + 1`, marking it visited when you enqueue it.
6. If the queue empties, return `-1`.

Example: on an open 3x3 grid, `shortest_path(grid, (0, 0), (2, 2))` returns `4`.

Trap: marking cells visited when you dequeue them (instead of when you enqueue) enqueues duplicates and can return a non-shortest path.
