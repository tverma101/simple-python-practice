# Grade Calculator — implement the 11 functions in `grade_calculator.py`; `main()` reads a name and 3 grades, then prints a report or an invalid-grade message

1. Input helpers: `get_student_name()` returns `input("Enter student name: ")`; `get_grade(prompt)` returns `int(input(prompt))` — call it with `"Enter grade 1: "`, `"Enter grade 2: "`, `"Enter grade 3: "`.
2. Checks and average: `is_valid_grade(grade)` is `True` only for 0–100; `all_grades_valid(g1, g2, g3)` needs all three valid; `calculate_average(g1, g2, g3)` returns `(g1 + g2 + g3) / 3`.
3. Results: `get_letter_grade`, `get_pass_status`, `get_result_message`, `get_summer_school_classes` — use only the `>` thresholds below.
4. Output: `print_report(name, g1, g2, g3, average, letter, status, message, summer)` prints every value; `main()` wires steps 1–3 together and prints `Invalid grade. Grades must be from 0 to 100.` instead of a report when any grade is invalid. Keep the `if __name__ == "__main__": main()` guard.
5. Run `python -m pytest tests/ -q`; fix failures one function at a time.

Rules — `>` only, never `>=`; no `while`, `try`, or `except`:

- Letter: `average > 89` → `A`, `> 79` → `B`, `> 69` → `C`, `> 59` → `D`, else `F`.
- Status: A–D → `"Pass"`, F → `"Fail"`.
- Messages: Pass → `You passed. You can go to Disney World!` · Fail → `You failed. You must go to summer school.`
- Summer classes: Pass → 0; Fail → `average > 49`: 1, `> 39`: 2, `> 29`: 3, else 4.

Example: Maya, grades 95, 88, 91 → average 91.33333333333333, letter `A`, `"Pass"`, 0 summer classes.

Trap: `>= 90` for A (or printing inside helpers instead of returning) breaks boundary tests like 89 → `B` and 59 → `F`. Return values from helpers; only `main()` and `print_report` print.
