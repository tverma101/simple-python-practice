package main

import "testing"

func assertTrue(t *testing.T, actual bool) {
	t.Helper()
	if !actual {
		t.Fatalf("expected:<true> but was:<false>")
	}
}

func assertFalse(t *testing.T, actual bool) {
	t.Helper()
	if actual {
		t.Fatalf("expected:<false> but was:<true>")
	}
}

func assertEqString(t *testing.T, expected string, actual string) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%s> but was:<%s>", expected, actual)
	}
}

func assertEqInt(t *testing.T, expected int, actual int) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%d> but was:<%d>", expected, actual)
	}
}

func assertEqFloat(t *testing.T, expected float64, actual float64) {
	t.Helper()
	diff := actual - expected
	if diff < 0 {
		diff = -diff
	}
	if diff > 0.000001 {
		t.Fatalf("expected:<%v> but was:<%v>", expected, actual)
	}
}

func TestIsValidGrade(t *testing.T) {
	assertTrue(t, isValidGrade(0))
	assertTrue(t, isValidGrade(59))
	assertTrue(t, isValidGrade(100))
	assertFalse(t, isValidGrade(-1))
	assertFalse(t, isValidGrade(101))
}

func TestAllGradesValid(t *testing.T) {
	assertTrue(t, allGradesValid(90, 80, 70))
	assertTrue(t, allGradesValid(0, 50, 100))
	assertFalse(t, allGradesValid(-1, 80, 70))
	assertFalse(t, allGradesValid(90, 101, 70))
	assertFalse(t, allGradesValid(90, 80, 150))
}

func TestCalculateAverage(t *testing.T) {
	assertEqFloat(t, 80.0, calculateAverage(90, 80, 70))
	assertEqFloat(t, 100.0, calculateAverage(100, 100, 100))
	assertEqFloat(t, 0.0, calculateAverage(0, 0, 0))
	assertEqFloat(t, 50.0, calculateAverage(55, 45, 50))
}

func TestGetLetterGrade(t *testing.T) {
	assertEqString(t, "A", getLetterGrade(100))
	assertEqString(t, "A", getLetterGrade(90))
	assertEqString(t, "B", getLetterGrade(89))
	assertEqString(t, "B", getLetterGrade(80))
	assertEqString(t, "C", getLetterGrade(79))
	assertEqString(t, "C", getLetterGrade(70))
	assertEqString(t, "D", getLetterGrade(69))
	assertEqString(t, "D", getLetterGrade(60))
	assertEqString(t, "F", getLetterGrade(59))
	assertEqString(t, "F", getLetterGrade(0))
}

func TestGetPassStatus(t *testing.T) {
	assertEqString(t, "Pass", getPassStatus("A"))
	assertEqString(t, "Pass", getPassStatus("B"))
	assertEqString(t, "Pass", getPassStatus("C"))
	assertEqString(t, "Pass", getPassStatus("D"))
	assertEqString(t, "Fail", getPassStatus("F"))
}

func TestGetResultMessage(t *testing.T) {
	assertEqString(t, "You passed. You can go to Disney World!", getResultMessage("Pass"))
	assertEqString(t, "You failed. You must go to summer school.", getResultMessage("Fail"))
}

func TestGetSummerSchoolClasses(t *testing.T) {
	assertEqInt(t, 0, getSummerSchoolClasses(95, "Pass"))
	assertEqInt(t, 0, getSummerSchoolClasses(60, "Pass"))
	assertEqInt(t, 1, getSummerSchoolClasses(59, "Fail"))
	assertEqInt(t, 1, getSummerSchoolClasses(50, "Fail"))
	assertEqInt(t, 2, getSummerSchoolClasses(49, "Fail"))
	assertEqInt(t, 2, getSummerSchoolClasses(40, "Fail"))
	assertEqInt(t, 3, getSummerSchoolClasses(39, "Fail"))
	assertEqInt(t, 3, getSummerSchoolClasses(30, "Fail"))
	assertEqInt(t, 4, getSummerSchoolClasses(29, "Fail"))
	assertEqInt(t, 4, getSummerSchoolClasses(0, "Fail"))
}
