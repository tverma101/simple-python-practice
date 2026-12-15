public class SortingBasicsTest {
    static void assertArrayEq(int[] expected, int[] actual) {
        if (!java.util.Arrays.equals(expected, actual)) {
            throw new AssertionError("expected:<" + java.util.Arrays.toString(expected)
                    + "> but was:<" + java.util.Arrays.toString(actual) + ">");
        }
    }

    public static void testShuffledArray() {
        assertArrayEq(new int[]{1, 2, 5, 7, 9}, SortingBasics.bubbleSort(new int[]{5, 2, 9, 1, 7}));
    }
    public static void testAlreadySortedAndReversed() {
        assertArrayEq(new int[]{1, 2, 3}, SortingBasics.bubbleSort(new int[]{1, 2, 3}));
        assertArrayEq(new int[]{1, 2, 3}, SortingBasics.bubbleSort(new int[]{3, 2, 1}));
    }
    public static void testEmptyAndSingle() {
        assertArrayEq(new int[]{}, SortingBasics.bubbleSort(new int[]{}));
        assertArrayEq(new int[]{42}, SortingBasics.bubbleSort(new int[]{42}));
    }
    public static void testDuplicatesAndNegatives() {
        assertArrayEq(new int[]{-5, -1, 0, 3, 3}, SortingBasics.bubbleSort(new int[]{3, -1, 3, 0, -5}));
    }
    public static void testInputNotModified() {
        int[] data = {4, 1, 3};
        int[] result = SortingBasics.bubbleSort(data);
        assertArrayEq(new int[]{1, 3, 4}, result);
        assertArrayEq(new int[]{4, 1, 3}, data);
        if (result == data) {
            throw new AssertionError("expected:<new array> but was:<same array>");
        }
    }
}
