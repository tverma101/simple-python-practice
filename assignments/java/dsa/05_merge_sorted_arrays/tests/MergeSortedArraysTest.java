public class MergeSortedArraysTest {
    static void assertArrayEq(int[] expected, int[] actual) {
        if (!java.util.Arrays.equals(expected, actual)) {
            throw new AssertionError("expected:<" + java.util.Arrays.toString(expected)
                    + "> but was:<" + java.util.Arrays.toString(actual) + ">");
        }
    }

    public static void testInterleaved() {
        assertArrayEq(new int[]{1, 2, 3, 4, 5, 6},
                MergeSortedArrays.mergeSorted(new int[]{1, 3, 5}, new int[]{2, 4, 6}));
    }
    public static void testOneListEntirelySmaller() {
        assertArrayEq(new int[]{1, 2, 10, 20, 30},
                MergeSortedArrays.mergeSorted(new int[]{1, 2}, new int[]{10, 20, 30}));
        assertArrayEq(new int[]{1, 2, 10, 20},
                MergeSortedArrays.mergeSorted(new int[]{10, 20}, new int[]{1, 2}));
    }
    public static void testEmptyInputs() {
        assertArrayEq(new int[]{}, MergeSortedArrays.mergeSorted(new int[]{}, new int[]{}));
        assertArrayEq(new int[]{1, 2}, MergeSortedArrays.mergeSorted(new int[]{1, 2}, new int[]{}));
        assertArrayEq(new int[]{3, 4}, MergeSortedArrays.mergeSorted(new int[]{}, new int[]{3, 4}));
    }
    public static void testDuplicatesAndNegatives() {
        assertArrayEq(new int[]{1, 2, 2, 2, 3},
                MergeSortedArrays.mergeSorted(new int[]{1, 2, 2}, new int[]{2, 3}));
        assertArrayEq(new int[]{-5, -1, 0, 1, 5},
                MergeSortedArrays.mergeSorted(new int[]{-5, 0, 5}, new int[]{-1, 1}));
    }
    public static void testInputsNotModified() {
        int[] a = {1, 3};
        int[] b = {2, 4};
        MergeSortedArrays.mergeSorted(a, b);
        assertArrayEq(new int[]{1, 3}, a);
        assertArrayEq(new int[]{2, 4}, b);
    }
}
