Implement the pure helpers in `lesson03.rs`: `pub fn is_valid_grade(grade: i32) -> bool`, `pub fn all_grades_valid(grade1: i32, grade2: i32, grade3: i32) -> bool`, `pub fn calculate_average(grade1: i32, grade2: i32, grade3: i32) -> f64`, `pub fn get_letter_grade(average: f64) -> String`, `pub fn get_pass_status(letter_grade: &str) -> String`, `pub fn get_result_message(status: &str) -> String`, and `pub fn get_summer_school_classes(average: f64, status: &str) -> i32`.

1. `is_valid_grade` is `true` only for 0 to 100 inclusive; `all_grades_valid` needs all three valid.
2. `calculate_average` returns `(grade1 + grade2 + grade3) as f64 / 3.0`.
3. Letter uses only `>` thresholds: `> 89` is `A`, `> 79` is `B`, `> 69` is `C`, `> 59` is `D`, else `F`, returned as `String`.
4. Status: `F` is `Fail`, otherwise `Pass`; message: `Pass` is `You passed. You can go to Disney World!`, otherwise `You failed. You must go to summer school.`
5. Summer classes: `Pass` is 0; for `Fail`, `> 49` is 1, `> 39` is 2, `> 29` is 3, else 4.
6. Run `ducky test`.

Example: `calculate_average(95, 88, 91)` is about `91.33`, so `get_letter_grade` returns `"A"` and `get_pass_status("A")` returns `"Pass"`.

Trap: `>= 90` for A breaks the boundary test `89.0` returns `"B"` — use `>` only and return values, never print.
