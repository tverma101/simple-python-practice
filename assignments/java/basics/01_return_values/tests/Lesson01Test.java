public class Lesson01Test {
    static void assertEq(int expected, int actual) {
        if (expected != actual) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }

    public static void testAddsTwoNumbers() { assertEq(5, Lesson01.addNumbers(2, 3)); }
    public static void testAddsZero() { assertEq(8, Lesson01.addNumbers(0, 8)); }
    public static void testAddsNegativeNumbers() { assertEq(-6, Lesson01.addNumbers(-2, -4)); }
}
