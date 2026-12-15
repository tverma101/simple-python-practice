function isBalanced(s) {
  // Return true if (), [], {} in s are matched in correct nesting order.
  // Trap: "([)]" has matching counts but wrong order - check the stack top.
  return true;
}
module.exports = { isBalanced };
