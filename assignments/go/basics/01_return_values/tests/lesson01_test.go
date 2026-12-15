package main

import "testing"

func assertEqInt(t *testing.T, expected int, actual int) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%d> but was:<%d>", expected, actual)
	}
}

func TestAddsTwoNumbers(t *testing.T) { assertEqInt(t, 5, addNumbers(2, 3)) }
func TestAddsZero(t *testing.T)       { assertEqInt(t, 8, addNumbers(0, 8)) }
func TestAddsNegativeNumbers(t *testing.T) {
	assertEqInt(t, -6, addNumbers(-2, -4))
	assertEqInt(t, 0, addNumbers(-3, 3))
}
