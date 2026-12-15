const { shortestPath } = require('../bfsGrid.ts');

test('open grid manhattan distance', () => {
  const grid: string[] = ["...", "...", "..."];
  assertEq(4, shortestPath(grid, 0, 0, 2, 2));
  assertEq(2, shortestPath(grid, 0, 0, 0, 2));
});
test('same start and target', () => {
  const grid: string[] = ["...", "...", "..."];
  assertEq(0, shortestPath(grid, 1, 1, 1, 1));
});
test('detour around wall', () => {
  const grid: string[] = [".#.", "...", "..."];
  assertEq(4, shortestPath(grid, 0, 0, 0, 2));
});
test('unreachable target', () => {
  const grid: string[] = [".#.", "###", ".#."];
  assertEq(-1, shortestPath(grid, 0, 0, 2, 2));
});
test('invalid positions', () => {
  const grid: string[] = ["...", "...", "..."];
  assertEq(-1, shortestPath(grid, -1, 0, 0, 0));
  assertEq(-1, shortestPath(grid, 0, 0, 3, 3));
  const walled: string[] = ["#..", "...", "..."];
  assertEq(-1, shortestPath(walled, 0, 0, 2, 2));
});
test('empty grid', () => { assertEq(-1, shortestPath([], 0, 0, 0, 0)); });
