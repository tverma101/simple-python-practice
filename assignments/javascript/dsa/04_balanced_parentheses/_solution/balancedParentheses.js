function isBalanced(s) {
  const stack = [];
  const matching = { ")": "(", "]": "[", "}": "{" };
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (ch === "(" || ch === "[" || ch === "{") {
      stack.push(ch);
    } else if (ch === ")" || ch === "]" || ch === "}") {
      if (stack.length === 0) {
        return false;
      }
      if (stack.pop() !== matching[ch]) {
        return false;
      }
    }
  }
  return stack.length === 0;
}
module.exports = { isBalanced };
