Implement `isBalanced(s string) bool` in `balanced_parentheses.go` to return `true` only if every `(`, `[`, and `{` in `s` is closed by its matching bracket in the correct nesting order.

1. Create an empty stack, for example `var stack []rune`.
2. Scan `s` left to right with `for _, ch := range s`.
3. Push each opener `(`, `[`, or `{` onto the stack with `append`.
4. On a closer `)`, `]`, or `}`, return `false` if the stack is empty or its top is not the matching opener; otherwise pop it.
5. Ignore all non-bracket characters, then return `len(stack) == 0` at the end.
6. Run `ducky test`.

Example: `isBalanced("()[]{}")` returns `true`, but `isBalanced("([)]")` returns `false`.

Trap: counting matching pairs is not enough - `"([)]"` has the right counts but wrong nesting, so compare each closer against the stack top.
