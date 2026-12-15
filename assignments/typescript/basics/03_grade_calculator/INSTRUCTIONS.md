Implement the pure helpers in `lesson03.ts`, including `calculateAverage(grade1: number, grade2: number, grade3: number): number`, `getLetterGrade(average: number): string`, and `getSummerSchoolClasses(average: number, status: string): number`. Keep `getStudentName`, `getGrade`, `printReport`, and `main` as console stubs; tests grade the pure helpers.

1. `isValidGrade(grade: number): boolean` is true only for 0 to 100; `allGradesValid` needs all three valid.
2. `calculateAverage` returns `(grade1 + grade2 + grade3) / 3`.
3. Letter uses only `>` thresholds: `> 89` is A, `> 79` is B, `> 69` is C, `> 59` is D, else F.
4. Status: F is Fail, A to D is Pass. Messages: Pass is `You passed. You can go to Disney World!` and Fail is `You failed. You must go to summer school.`
5. Summer classes: Pass is 0; Fail is 1 above 49, 2 above 39, 3 above 29, else 4.
6. Run `ducky test` and fix failures one helper at a time.

Example: `calculateAverage(90, 80, 70)` returns `80`, `getLetterGrade(89)` returns `"B"`, and `getSummerSchoolClasses(49, "Fail")` returns `2`.

Trap: `>= 90` for A breaks boundary tests like 89 returning B - use `>` only, and return values from helpers instead of logging inside them.
