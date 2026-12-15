package main

import "testing"

func assertEqInt(t *testing.T, expected int, actual int) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%d> but was:<%d>", expected, actual)
	}
}

func TestOpenGridManhattanDistance(t *testing.T) {
	grid := []string{"...", "...", "..."}
	assertEqInt(t, 4, shortestPath(grid, 0, 0, 2, 2))
	assertEqInt(t, 2, shortestPath(grid, 0, 0, 0, 2))
}
func TestSameStartAndTarget(t *testing.T) {
	grid := []string{"...", "...", "..."}
	assertEqInt(t, 0, shortestPath(grid, 1, 1, 1, 1))
}
func TestDetourAroundWall(t *testing.T) {
	grid := []string{".#.", "...", "..."}
	assertEqInt(t, 4, shortestPath(grid, 0, 0, 0, 2))
}
func TestUnreachableTarget(t *testing.T) {
	grid := []string{".#.", "###", ".#."}
	assertEqInt(t, -1, shortestPath(grid, 0, 0, 2, 2))
}
func TestInvalidPositions(t *testing.T) {
	grid := []string{"...", "...", "..."}
	assertEqInt(t, -1, shortestPath(grid, -1, 0, 0, 0))
	assertEqInt(t, -1, shortestPath(grid, 0, 0, 3, 3))
	walled := []string{"#..", "...", "..."}
	assertEqInt(t, -1, shortestPath(walled, 0, 0, 2, 2))
}
func TestEmptyGrid(t *testing.T) {
	assertEqInt(t, -1, shortestPath([]string{}, 0, 0, 0, 0))
}
