is_balanced(s) returns True if the brackets `()`, `[]`, `{}` in s are correctly matched and nested, else False. Ignore all non-bracket characters.

1. Map each closer to its opener: `{")": "(", "]": "[", "}": "{"}`.
2. Scan s left to right with an empty stack.
3. Push every opening bracket onto the stack.
4. On a closer, return False if the stack is empty or its pop is not the matching opener.
5. At the end, return True only if the stack is empty.

Example: `is_balanced("a(b[c]d)e")` — push `(`, push `[`, `]` pops `[`, `)` pops `(`, stack empty, return True. `is_balanced("([)]")` returns False: `)` needs `(`, but the top is `[`.

Trap: only counting openers and closers — "([)]" has equal counts but wrong nesting. Also check for an empty stack before popping, and for leftover openers at the end.

Run: `ducky test` (or `python -m pytest tests/`).
