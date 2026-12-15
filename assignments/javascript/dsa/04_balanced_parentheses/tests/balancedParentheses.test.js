const { isBalanced } = require('../balancedParentheses.js');

test('simple pairs', () => {
  assertTrue(isBalanced("()"));
  assertTrue(isBalanced("[]"));
  assertTrue(isBalanced("{}"));
  assertTrue(isBalanced("()[]{}"));
});
test('nested correctly', () => {
  assertTrue(isBalanced("([{}])"));
  assertTrue(isBalanced("{[()]}"));
});
test('wrong order', () => {
  assertFalse(isBalanced("([)]"));
  assertFalse(isBalanced("}{"));
  assertFalse(isBalanced("][]["));
});
test('unclosed or extra', () => {
  assertFalse(isBalanced("("));
  assertFalse(isBalanced(")"));
  assertFalse(isBalanced("(()"));
  assertFalse(isBalanced("())"));
});
test('ignores other characters', () => {
  assertTrue(isBalanced("a(b[c]d)e"));
  assertTrue(isBalanced("hello"));
  assertFalse(isBalanced("x[y"));
});
test('empty string', () => {
  assertTrue(isBalanced(""));
});
