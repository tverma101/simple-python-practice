public class BalancedParenthesesTest {
    static void assertEq(boolean expected, boolean actual) {
        if (expected != actual) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }

    public static void testSimplePairs() {
        assertEq(true, BalancedParentheses.isBalanced("()"));
        assertEq(true, BalancedParentheses.isBalanced("[]"));
        assertEq(true, BalancedParentheses.isBalanced("{}"));
        assertEq(true, BalancedParentheses.isBalanced("()[]{}"));
    }
    public static void testNestedCorrectly() {
        assertEq(true, BalancedParentheses.isBalanced("([{}])"));
        assertEq(true, BalancedParentheses.isBalanced("{[()]}"));
    }
    public static void testWrongOrder() {
        assertEq(false, BalancedParentheses.isBalanced("([)]"));
        assertEq(false, BalancedParentheses.isBalanced("}{"));
        assertEq(false, BalancedParentheses.isBalanced("][]["));
    }
    public static void testUnclosedOrExtra() {
        assertEq(false, BalancedParentheses.isBalanced("("));
        assertEq(false, BalancedParentheses.isBalanced(")"));
        assertEq(false, BalancedParentheses.isBalanced("(()"));
        assertEq(false, BalancedParentheses.isBalanced("())"));
    }
    public static void testIgnoresOtherCharacters() {
        assertEq(true, BalancedParentheses.isBalanced("a(b[c]d)e"));
        assertEq(true, BalancedParentheses.isBalanced("hello"));
        assertEq(false, BalancedParentheses.isBalanced("x[y"));
    }
    public static void testEmptyString() {
        assertEq(true, BalancedParentheses.isBalanced(""));
    }
}
