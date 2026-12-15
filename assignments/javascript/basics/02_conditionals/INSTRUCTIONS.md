In `lesson02.js`, implement `isPositive(n)` so it returns `true` if `n > 0` and `false` otherwise.

1. Open `lesson02.js` and find `isPositive`.
2. Use an `if` statement to check whether `n > 0`.
3. Return `true` when the condition holds, and `false` otherwise.
4. Run `ducky test`.

Example: `isPositive(5)` returns `true`, `isPositive(-3)` returns `false`, and `isPositive(0)` returns `false`.

Trap: `n >= 0` looks harmless but returns `true` for `0` - the test expects `false`, so the comparison must stay strict.
