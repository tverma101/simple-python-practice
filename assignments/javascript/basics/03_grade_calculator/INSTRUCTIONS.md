In `lesson03.js`, implement the seven pure grade helpers exported at the bottom: `isValidGrade(grade)`, `allGradesValid(g1, g2, g3)`, `calculateAverage(g1, g2, g3)`, `getLetterGrade(average)`, `getPassStatus(letter)`, `getResultMessage(status)`, and `getSummerSchoolClasses(average, status)`.

1. `isValidGrade` returns `true` only for 0 to 100 inclusive; `allGradesValid` returns `true` only when all three grades are valid.
2. `calculateAverage` returns `(g1 + g2 + g3) / 3`.
3. `getLetterGrade` uses only `>` thresholds: `> 89` is `A`, `> 79` is `B`, `> 69` is `C`, `> 59` is `D`, otherwise `F`.
4. `getPassStatus` returns `Pass` for A-D and `Fail` for F; `getResultMessage` returns `You passed. You can go to Disney World!` for Pass and `You failed. You must go to summer school.` for Fail.
5. `getSummerSchoolClasses` returns 0 for Pass, otherwise `> 49` gives 1, `> 39` gives 2, `> 29` gives 3, else 4.
6. Run `ducky test`.

Example: `calculateAverage(95, 88, 91)` returns `91.33333333333333`, and `getLetterGrade(91.33333333333333)` returns `A` with `getSummerSchoolClasses(91.33333333333333, "Pass")` returning `0`.

Trap: `>= 90` for A breaks the boundary case, because `getLetterGrade(89)` must return `B` and `getLetterGrade(59)` must return `F` - use `>` only, never `>=`.
