function shortestPath(grid, sr, sc, tr, tc) {
  if (grid.length === 0) {
    return -1;
  }
  const rows = grid.length;
  const cols = grid[0].length;
  function inBounds(r, c) {
    return r >= 0 && r < rows && c >= 0 && c < cols;
  }
  if (!inBounds(sr, sc) || !inBounds(tr, tc)) {
    return -1;
  }
  if (grid[sr][sc] === "#" || grid[tr][tc] === "#") {
    return -1;
  }
  if (sr === tr && sc === tc) {
    return 0;
  }
  const visited = [];
  for (let r = 0; r < rows; r++) {
    visited.push(new Array(cols).fill(false));
  }
  const queue = [[sr, sc, 0]];
  visited[sr][sc] = true;
  const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  while (queue.length > 0) {
    const cur = queue.shift();
    const r = cur[0];
    const c = cur[1];
    const dist = cur[2];
    for (const d of dirs) {
      const nr = r + d[0];
      const nc = c + d[1];
      if (!inBounds(nr, nc) || visited[nr][nc]) {
        continue;
      }
      if (grid[nr][nc] === "#") {
        continue;
      }
      if (nr === tr && nc === tc) {
        return dist + 1;
      }
      visited[nr][nc] = true;
      queue.push([nr, nc, dist + 1]);
    }
  }
  return -1;
}
module.exports = { shortestPath };
