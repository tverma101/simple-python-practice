public class BfsGrid {
    public static int shortestPath(String[] grid, int sr, int sc, int tr, int tc) {
        if (grid.length == 0) {
            return -1;
        }
        int rows = grid.length;
        int cols = grid[0].length();
        if (!inBounds(rows, cols, sr, sc) || !inBounds(rows, cols, tr, tc)) {
            return -1;
        }
        if (grid[sr].charAt(sc) == '#' || grid[tr].charAt(tc) == '#') {
            return -1;
        }
        if (sr == tr && sc == tc) {
            return 0;
        }
        boolean[][] visited = new boolean[rows][cols];
        java.util.ArrayDeque<int[]> queue = new java.util.ArrayDeque<>();
        visited[sr][sc] = true;
        queue.add(new int[]{sr, sc, 0});
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            int r = cur[0];
            int c = cur[1];
            int dist = cur[2];
            for (int[] d : dirs) {
                int nr = r + d[0];
                int nc = c + d[1];
                if (!inBounds(rows, cols, nr, nc) || visited[nr][nc]) {
                    continue;
                }
                if (grid[nr].charAt(nc) == '#') {
                    continue;
                }
                if (nr == tr && nc == tc) {
                    return dist + 1;
                }
                visited[nr][nc] = true;
                queue.add(new int[]{nr, nc, dist + 1});
            }
        }
        return -1;
    }
    private static boolean inBounds(int rows, int cols, int r, int c) {
        return r >= 0 && r < rows && c >= 0 && c < cols;
    }
}
