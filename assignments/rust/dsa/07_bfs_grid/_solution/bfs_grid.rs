pub fn shortest_path(grid: &[&str], sr: i32, sc: i32, tr: i32, tc: i32) -> i32 {
    if grid.is_empty() {
        return -1;
    }
    let rows = grid.len() as i32;
    let cols = grid[0].len() as i32;
    let in_bounds = |r: i32, c: i32| r >= 0 && r < rows && c >= 0 && c < cols;
    if !in_bounds(sr, sc) || !in_bounds(tr, tc) {
        return -1;
    }
    let cell = |r: i32, c: i32| grid[r as usize].as_bytes()[c as usize] as char;
    if cell(sr, sc) == '#' || cell(tr, tc) == '#' {
        return -1;
    }
    if sr == tr && sc == tc {
        return 0;
    }
    let mut visited = vec![vec![false; cols as usize]; rows as usize];
    let mut queue: std::collections::VecDeque<(i32, i32, i32)> = std::collections::VecDeque::new();
    visited[sr as usize][sc as usize] = true;
    queue.push_back((sr, sc, 0));
    let dirs: [(i32, i32); 4] = [(1, 0), (-1, 0), (0, 1), (0, -1)];
    while let Some((r, c, dist)) = queue.pop_front() {
        for (dr, dc) in dirs {
            let nr = r + dr;
            let nc = c + dc;
            if !in_bounds(nr, nc) || visited[nr as usize][nc as usize] {
                continue;
            }
            if cell(nr, nc) == '#' {
                continue;
            }
            if nr == tr && nc == tc {
                return dist + 1;
            }
            visited[nr as usize][nc as usize] = true;
            queue.push_back((nr, nc, dist + 1));
        }
    }
    -1
}
