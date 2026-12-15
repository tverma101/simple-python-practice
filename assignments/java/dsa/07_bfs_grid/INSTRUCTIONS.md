# BFS on a Grid

## Goal

Find the **shortest path** (fewest moves) between two cells of a grid using breadth-first search (BFS).

## Signature

```java
public static int shortestPath(String[] grid, int sr, int sc, int tr, int tc)
```

## Examples

- On an open 3x3 grid, `shortestPath(grid, 0, 0, 2, 2)` returns `4`
- If start equals target, the answer is `0`
- If the target is walled off, the answer is `-1`

## Constraints

- `grid` is an array of equal-length strings. `'#'` is a wall; any other character is open floor.
- Coordinates are 0-based `(row, col)`. Moves are up/down/left/right (no diagonals).
- Return the number of moves, `0` when start equals target, and `-1` when the target is unreachable or either position is out of bounds or on a wall.
- BFS explores in order of increasing distance, so the first time you reach the target you have the shortest path. Mark cells visited when you enqueue them.

## Hints

- Use a queue holding `(row, col, distance)` triples.
- Visit neighbors in the four directions; skip walls, out-of-bounds cells, and visited cells.
- If the queue empties without reaching the target, return `-1`.

## Running the tests

Run the tests with:

```bash
ducky test
```
