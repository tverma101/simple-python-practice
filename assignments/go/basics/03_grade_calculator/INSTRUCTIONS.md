Implement the 7 functions in `lesson03.go`: `isValidGrade(grade int) bool`, `allGradesValid(grade1 int, grade2 int, grade3 int) bool`, `calculateAverage(grade1 int, grade2 int, grade3 int) float64`, `getLetterGrade(average float64) string`, `getPassStatus(letterGrade string) string`, `getResultMessage(status string) string`, `getSummerSchoolClasses(average float64, status string) int`.

1. `isValidGrade` is true only for 0 to 100; `allGradesValid` needs all three valid.
2. `calculateAverage` returns `(grade1 + grade2 + grade3) / 3` as a `float64`.
3. Letter with `>` only: `average > 89` is A, `> 79` is B, `> 69` is C, `> 59` is D, else F.
4. Status: A to D is `Pass`, F is `Fail`. Message: Pass is `You passed. You can go to Disney World!`, Fail is `You failed. You must go to summer school.`
5. Summer classes: Pass is 0; Fail is `average > 49` gives 1, `> 39` gives 2, `> 29` gives 3, else 4.
6. Run `ducky test`; fix failures one function at a time.

Example: grades 95, 88, 91 give average about 91.33, letter `A`, `Pass`, and 0 summer classes.

Trap: using `>= 90` for A breaks the boundary tests, since 89 must give `B` and 59 must give `F` - use `>` thresholds only.
