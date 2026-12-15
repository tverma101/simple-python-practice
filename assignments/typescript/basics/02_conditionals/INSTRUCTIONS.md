Implement `isPositive(n: number): boolean` in `lesson02.ts` so it returns `true` only when `n > 0`.

1. Open `lesson02.ts` and find `isPositive`.
2. Use an `if` statement to check `n > 0`.
3. Return `true` inside the branch and `false` after it.
4. Run `ducky test` and check all tests pass.

Example: `isPositive(5)` returns `true`, `isPositive(-3)` returns `false`, and `isPositive(0)` returns `false`.

Trap: `n >= 0` wrongly returns `true` for `0` - the check is strict, `n > 0`.
