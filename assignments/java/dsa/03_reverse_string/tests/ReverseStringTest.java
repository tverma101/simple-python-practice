public class ReverseStringTest {
    static void assertEq(String expected, String actual) {
        if (expected == null ? actual != null : !expected.equals(actual)) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }

    public static void testBasicWord() {
        assertEq("olleh", ReverseString.reverseString("hello"));
        assertEq("nohtyP", ReverseString.reverseString("Python"));
    }
    public static void testEmptyAndSingle() {
        assertEq("", ReverseString.reverseString(""));
        assertEq("a", ReverseString.reverseString("a"));
    }
    public static void testPalindrome() {
        assertEq("racecar", ReverseString.reverseString("racecar"));
    }
    public static void testSpacesAndPunctuation() {
        assertEq("!ereht ih", ReverseString.reverseString("hi there!"));
        assertEq("dc ba", ReverseString.reverseString("ab cd"));
    }
    public static void testDigits() {
        assertEq("54321", ReverseString.reverseString("12345"));
    }
}
