Implement `pub fn is_balanced(s: &str) -> bool` in `balanced_parentheses.rs` to return `true` only if every `(`, `[`, and `{` is closed by its matching bracket in correct nesting order.

1. Create an empty stack, for example `let mut stack: Vec<char> = Vec::new();`.
2. Scan `s.chars()` left to right.
3. Push each opener `(`, `[`, or `{` onto the stack.
4. On a closer `)`, `]`, or `}`, return `false` if the stack is empty or its popped top is not the matching opener.
5. Ignore other characters, then return `stack.is_empty()`.
6. Run `ducky test`.

Example: `is_balanced("()[]{}")` returns `true`, but `is_balanced("([)]")` returns `false`.

Trap: counting pairs is not enough — `"([)]"` has right counts but wrong nesting, so check the stack top.
