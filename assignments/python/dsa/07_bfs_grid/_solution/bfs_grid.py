# BFS on a Grid


def shortest_path(grid, start, target):
    if not grid:
        return -1
    rows = len(grid)
    cols = len(grid[0])
    sr, sc = start
    tr, tc = target
    for r, c in (start, target):
        if not (0 <= r < rows and 0 <= c < cols):
            return -1
        if grid[r][c] == "#":
            return -1
    if start == target:
        return 0
    visited = {start}
    queue = [(sr, sc, 0)]
    head = 0
    while head < len(queue):
        r, c, dist = queue[head]
        head += 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == "#" or (nr, nc) in visited:
                continue
            if (nr, nc) == target:
                return dist + 1
            visited.add((nr, nc))
            queue.append((nr, nc, dist + 1))
    return -1
