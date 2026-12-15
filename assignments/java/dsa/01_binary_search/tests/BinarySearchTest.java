public class BinarySearchTest {
    static void assertEq(int expected, int actual) {
        if (expected != actual) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }

    public static void testFindsMiddleElement() {
        assertEq(2, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 5));
    }
    public static void testFindsFirstAndLast() {
        assertEq(0, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 1));
        assertEq(4, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 9));
    }
    public static void testMissingReturnsMinusOne() {
        assertEq(-1, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 4));
        assertEq(-1, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 0));
        assertEq(-1, BinarySearch.binarySearch(new int[]{1, 3, 5, 7, 9}, 10));
    }
    public static void testEmptyAndSingle() {
        assertEq(-1, BinarySearch.binarySearch(new int[]{}, 5));
        assertEq(0, BinarySearch.binarySearch(new int[]{42}, 42));
        assertEq(-1, BinarySearch.binarySearch(new int[]{42}, 7));
    }
    public static void testNegatives() {
        assertEq(1, BinarySearch.binarySearch(new int[]{-10, -3, 0, 4, 9}, -3));
        assertEq(4, BinarySearch.binarySearch(new int[]{-10, -3, 0, 4, 9}, 9));
    }
}
