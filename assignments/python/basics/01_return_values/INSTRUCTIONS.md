# Return `a + b` from `add_numbers(a, b)` in `lesson_01.py`

1. Open `lesson_01.py` and find `add_numbers(a, b)`.
2. Delete `pass`.
3. Add `return a + b` as the only body line.
4. Run `python -m pytest tests/ -q` and check all 3 tests pass.

Example: `add_numbers(2, 3)` returns `5`; `add_numbers(-2, -4)` returns `-6`.

Trap: `print(a + b)` shows on screen but returns `None`, so every test fails. Use `return`, not `print`.
