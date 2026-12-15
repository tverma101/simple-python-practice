const { shortestPath } = require('../bfsGrid.js');

test('open grid manhattan distance', () => {
  const grid = ["...", "...", "..."];
  assertEq(4, shortestPath(grid, 0, 0, 2, 2));
  assertEq(2, shortestPath(grid, 0, 0, 0, 2));
});
test('same start and target', () => {
  const grid = ["...", "...", "..."];
  assertEq(0, shortestPath(grid, 1, 1, 1, 1));
});
test('detour around wall', () => {
  const grid = [".#.", "...", "..."];
  assertEq(4, shortestPath(grid, 0, 0, 0, 2));
});
test('unreachable target', () => {
  const grid = [".#.", "###", ".#."];
  assertEq(-1, shortestPath(grid, 0, 0, 2, 2));
});
test('invalid positions', () => {
  const grid = ["...", "...", "..."];
  assertEq(-1, shortestPath(grid, -1, 0, 0, 0));
  assertEq(-1, shortestPath(grid, 0, 0, 3, 3));
  const walled = ["#..", "...", "..."];
  assertEq(-1, shortestPath(walled, 0, 0, 2, 2));
});
test('empty grid', () => {
  assertEq(-1, shortestPath([], 0, 0, 0, 0));
});
