# Balanced Parentheses

## Goal

Decide whether the brackets in a string are **balanced**: every opening bracket is closed by the matching bracket, in the correct nesting order.

## Signature

```java
public static boolean isBalanced(String s)
```

## Examples

- `isBalanced("()[]{}")` returns `true`
- `isBalanced("([)]")` returns `false` (wrong nesting order)
- `isBalanced("(()")` returns `false` (one bracket left unclosed)
- `isBalanced("")` returns `true`

## Constraints

- Bracket types are `()`, `[]`, and `{}`.
- Ignore all characters that are not brackets.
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
