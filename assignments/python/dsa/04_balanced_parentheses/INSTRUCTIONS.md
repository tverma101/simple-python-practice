# Balanced Parentheses

## Goal

Decide whether the brackets in a string are **balanced**: every opening bracket is closed by the matching bracket, in the correct nesting order.

## Signature

```python
def is_balanced(s):
```

## Examples

- `is_balanced("()[]{}")` returns `True`
- `is_balanced("([)]")` returns `False` (wrong nesting order)
- `is_balanced("(()")` returns `False` (one bracket left unclosed)
- `is_balanced("")` returns `True`

## Constraints

- Bracket types are `()`, `[]`, and `{}`.
- Ignore all characters that are not brackets.
- Return a boolean (`True` / `False`), not a string.
- A stack is the natural tool: push openers, and each closer must match the most recent opener.

## Hints

- Scan left to right. Push every opening bracket onto a stack.
- When you see a closing bracket, it must match the bracket on top of the stack.
- At the end the string is balanced only if the stack is empty.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
