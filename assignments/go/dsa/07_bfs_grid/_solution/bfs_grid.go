package main

func shortestPath(grid []string, sr int, sc int, tr int, tc int) int {
	if len(grid) == 0 {
		return -1
	}
	rows := len(grid)
	cols := len(grid[0])
	inBounds := func(r int, c int) bool {
		return r >= 0 && r < rows && c >= 0 && c < cols
	}
	if !inBounds(sr, sc) || !inBounds(tr, tc) {
		return -1
	}
	if grid[sr][sc] == '#' || grid[tr][tc] == '#' {
		return -1
	}
	if sr == tr && sc == tc {
		return 0
	}
	visited := make([][]bool, rows)
	for i := range visited {
		visited[i] = make([]bool, cols)
	}
	type cell struct{ r, c, dist int }
	queue := []cell{{sr, sc, 0}}
	visited[sr][sc] = true
	dirs := [][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
	for len(queue) > 0 {
		cur := queue[0]
		queue = queue[1:]
		for _, d := range dirs {
			nr := cur.r + d[0]
			nc := cur.c + d[1]
			if !inBounds(nr, nc) || visited[nr][nc] {
				continue
			}
			if grid[nr][nc] == '#' {
				continue
			}
			if nr == tr && nc == tc {
				return cur.dist + 1
			}
			visited[nr][nc] = true
			queue = append(queue, cell{nr, nc, cur.dist + 1})
		}
	}
	return -1
}
