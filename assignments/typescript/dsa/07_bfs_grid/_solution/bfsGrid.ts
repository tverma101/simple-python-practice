function inBounds(rows: number, cols: number, r: number, c: number): boolean {
  return r >= 0 && r < rows && c >= 0 && c < cols;
}

function shortestPath(grid: string[], sr: number, sc: number, tr: number, tc: number): number {
  if (grid.length === 0) {
    return -1;
  }
  const rows: number = grid.length;
  const cols: number = grid[0].length;
  if (!inBounds(rows, cols, sr, sc) || !inBounds(rows, cols, tr, tc)) {
    return -1;
  }
  if (grid[sr][sc] === "#" || grid[tr][tc] === "#") {
    return -1;
  }
  if (sr === tr && sc === tc) {
    return 0;
  }
  const visited: boolean[][] = [];
  for (let r: number = 0; r < rows; r++) {
    const row: boolean[] = [];
    for (let c: number = 0; c < cols; c++) {
      row.push(false);
    }
    visited.push(row);
  }
  const queue: Array<[number, number, number]> = [[sr, sc, 0]];
  visited[sr][sc] = true;
  const dirs: Array<[number, number]> = [[1, 0], [-1, 0], [0, 1], [0, -1]];
  while (queue.length > 0) {
    const cur: [number, number, number] = queue.shift() as [number, number, number];
    const r: number = cur[0];
    const c: number = cur[1];
    const dist: number = cur[2];
    for (const d of dirs) {
      const nr: number = r + d[0];
      const nc: number = c + d[1];
      if (!inBounds(rows, cols, nr, nc) || visited[nr][nc]) {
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
