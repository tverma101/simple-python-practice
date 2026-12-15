Implement `isPositive(n int) bool` in `lesson02.go` so it returns `true` if `n > 0` and `false` otherwise.

1. Open `lesson02.go` and find `isPositive`.
2. Use an `if` statement to check whether `n > 0`.
3. Return `true` inside the `if`, and `false` after it.
4. Run `ducky test` and check all tests pass.

Example: `isPositive(5)` returns `true`, `isPositive(-3)` returns `false`, and `isPositive(0)` returns `false`.

Trap: zero is not positive, so `n >= 0` fails - the check is strictly `n > 0`.
