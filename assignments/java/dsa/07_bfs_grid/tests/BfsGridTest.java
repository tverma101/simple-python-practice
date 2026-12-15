public class BfsGridTest {
    static void assertEq(int expected, int actual) {
        if (expected != actual) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }

    public static void testOpenGridManhattanDistance() {
        String[] grid = {"...", "...", "..."};
        assertEq(4, BfsGrid.shortestPath(grid, 0, 0, 2, 2));
        assertEq(2, BfsGrid.shortestPath(grid, 0, 0, 0, 2));
    }
    public static void testSameStartAndTarget() {
        String[] grid = {"...", "...", "..."};
        assertEq(0, BfsGrid.shortestPath(grid, 1, 1, 1, 1));
    }
    public static void testDetourAroundWall() {
        String[] grid = {".#.", "...", "..."};
        assertEq(4, BfsGrid.shortestPath(grid, 0, 0, 0, 2));
    }
    public static void testUnreachableTarget() {
        String[] grid = {".#.", "###", ".#."};
        assertEq(-1, BfsGrid.shortestPath(grid, 0, 0, 2, 2));
    }
    public static void testInvalidPositions() {
        String[] grid = {"...", "...", "..."};
        assertEq(-1, BfsGrid.shortestPath(grid, -1, 0, 0, 0));
        assertEq(-1, BfsGrid.shortestPath(grid, 0, 0, 3, 3));
        String[] walled = {"#..", "...", "..."};
        assertEq(-1, BfsGrid.shortestPath(walled, 0, 0, 2, 2));
    }
    public static void testEmptyGrid() {
        assertEq(-1, BfsGrid.shortestPath(new String[]{}, 0, 0, 0, 0));
    }
}
