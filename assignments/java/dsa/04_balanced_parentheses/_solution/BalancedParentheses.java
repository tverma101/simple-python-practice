public class BalancedParentheses {
    public static boolean isBalanced(String s) {
        java.util.ArrayDeque<Character> stack = new java.util.ArrayDeque<>();
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch == '(' || ch == '[' || ch == '{') {
                stack.push(ch);
            } else if (ch == ')' || ch == ']' || ch == '}') {
                if (stack.isEmpty()) {
                    return false;
                }
                char open = stack.pop();
                boolean ok = (ch == ')' && open == '(')
                        || (ch == ']' && open == '[')
                        || (ch == '}' && open == '{');
                if (!ok) {
                    return false;
                }
            }
        }
        return stack.isEmpty();
    }
}
