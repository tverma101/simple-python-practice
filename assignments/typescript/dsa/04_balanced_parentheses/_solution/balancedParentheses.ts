function isBalanced(s: string): boolean {
  const stack: string[] = [];
  for (let i: number = 0; i < s.length; i++) {
    const ch: string = s[i];
    if (ch === "(" || ch === "[" || ch === "{") {
      stack.push(ch);
    } else if (ch === ")" || ch === "]" || ch === "}") {
      if (stack.length === 0) {
        return false;
      }
      const open: string = stack.pop() as string;
      const ok: boolean = (ch === ")" && open === "(") || (ch === "]" && open === "[") || (ch === "}" && open === "{");
      if (!ok) {
        return false;
      }
    }
  }
  return stack.length === 0;
}
module.exports = { isBalanced };
