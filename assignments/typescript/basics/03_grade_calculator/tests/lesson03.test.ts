const { isValidGrade, allGradesValid, calculateAverage, getLetterGrade, getPassStatus, getResultMessage, getSummerSchoolClasses } = require('../lesson03.ts');

test('isValidGrade accepts 0 to 100 only', () => {
  assertTrue(isValidGrade(0));
  assertTrue(isValidGrade(59));
  assertTrue(isValidGrade(100));
  assertFalse(isValidGrade(-1));
  assertFalse(isValidGrade(101));
});

test('allGradesValid needs all three valid', () => {
  assertTrue(allGradesValid(90, 80, 70));
  assertTrue(allGradesValid(0, 50, 100));
  assertFalse(allGradesValid(-1, 80, 70));
  assertFalse(allGradesValid(90, 101, 70));
  assertFalse(allGradesValid(90, 80, 150));
});

test('calculateAverage averages three grades', () => {
  assertEq(80, calculateAverage(90, 80, 70));
  assertEq(100, calculateAverage(100, 100, 100));
  assertEq(0, calculateAverage(0, 0, 0));
  assertEq(50, calculateAverage(55, 45, 50));
});

test('getLetterGrade uses strict thresholds', () => {
  assertEq("A", getLetterGrade(100));
  assertEq("A", getLetterGrade(90));
  assertEq("B", getLetterGrade(89));
  assertEq("B", getLetterGrade(80));
  assertEq("C", getLetterGrade(79));
  assertEq("C", getLetterGrade(70));
  assertEq("D", getLetterGrade(69));
  assertEq("D", getLetterGrade(60));
  assertEq("F", getLetterGrade(59));
  assertEq("F", getLetterGrade(0));
});

test('getPassStatus maps F to Fail and others to Pass', () => {
  assertEq("Pass", getPassStatus("A"));
  assertEq("Pass", getPassStatus("B"));
  assertEq("Pass", getPassStatus("C"));
  assertEq("Pass", getPassStatus("D"));
  assertEq("Fail", getPassStatus("F"));
});

test('getResultMessage matches the status', () => {
  assertEq("You passed. You can go to Disney World!", getResultMessage("Pass"));
  assertEq("You failed. You must go to summer school.", getResultMessage("Fail"));
});

test('getSummerSchoolClasses counts fail bands', () => {
  assertEq(0, getSummerSchoolClasses(95, "Pass"));
  assertEq(0, getSummerSchoolClasses(60, "Pass"));
  assertEq(1, getSummerSchoolClasses(59, "Fail"));
  assertEq(1, getSummerSchoolClasses(50, "Fail"));
  assertEq(2, getSummerSchoolClasses(49, "Fail"));
  assertEq(2, getSummerSchoolClasses(40, "Fail"));
  assertEq(3, getSummerSchoolClasses(39, "Fail"));
  assertEq(3, getSummerSchoolClasses(30, "Fail"));
  assertEq(4, getSummerSchoolClasses(29, "Fail"));
  assertEq(4, getSummerSchoolClasses(0, "Fail"));
});
