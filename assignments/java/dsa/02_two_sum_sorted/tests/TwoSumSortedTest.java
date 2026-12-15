public class TwoSumSortedTest {
    static void assertArrayEq(int[] expected, int[] actual) {
        if (!java.util.Arrays.equals(expected, actual)) {
            throw new AssertionError("expected:<" + java.util.Arrays.toString(expected)
                    + "> but was:<" + java.util.Arrays.toString(actual) + ">");
        }
    }

    public static void testBasicPair() {
        assertArrayEq(new int[]{0, 1}, TwoSumSorted.twoSumSorted(new int[]{2, 7, 11, 15}, 9));
        assertArrayEq(new int[]{2, 3}, TwoSumSorted.twoSumSorted(new int[]{2, 7, 11, 15}, 26));
    }
    public static void testPairAtFarEnds() {
        assertArrayEq(new int[]{0, 4}, TwoSumSorted.twoSumSorted(new int[]{1, 2, 3, 4, 5}, 6));
    }
    public static void testNoSolution() {
        assertArrayEq(new int[]{-1, -1}, TwoSumSorted.twoSumSorted(new int[]{1, 2, 3}, 100));
        assertArrayEq(new int[]{-1, -1}, TwoSumSorted.twoSumSorted(new int[]{5, 6, 7}, 4));
    }
    public static void testEmptyAndSingle() {
        assertArrayEq(new int[]{-1, -1}, TwoSumSorted.twoSumSorted(new int[]{}, 0));
        assertArrayEq(new int[]{-1, -1}, TwoSumSorted.twoSumSorted(new int[]{5}, 5));
    }
    public static void testNegatives() {
        assertArrayEq(new int[]{0, 2}, TwoSumSorted.twoSumSorted(new int[]{-3, 0, 4, 9}, 1));
        assertArrayEq(new int[]{0, 1}, TwoSumSorted.twoSumSorted(new int[]{-5, -1, 2, 8}, -6));
    }
}
