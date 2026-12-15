package main

import "testing"

func assertEqInt(t *testing.T, expected int, actual int) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%d> but was:<%d>", expected, actual)
	}
}

func TestFindsMiddleElement(t *testing.T) {
	assertEqInt(t, 2, binarySearch([]int{1, 3, 5, 7, 9}, 5))
}
func TestFindsFirstAndLast(t *testing.T) {
	assertEqInt(t, 0, binarySearch([]int{1, 3, 5, 7, 9}, 1))
	assertEqInt(t, 4, binarySearch([]int{1, 3, 5, 7, 9}, 9))
}
func TestMissingReturnsMinusOne(t *testing.T) {
	assertEqInt(t, -1, binarySearch([]int{1, 3, 5, 7, 9}, 4))
	assertEqInt(t, -1, binarySearch([]int{1, 3, 5, 7, 9}, 0))
	assertEqInt(t, -1, binarySearch([]int{1, 3, 5, 7, 9}, 10))
}
func TestEmptyAndSingle(t *testing.T) {
	assertEqInt(t, -1, binarySearch([]int{}, 5))
	assertEqInt(t, 0, binarySearch([]int{42}, 42))
	assertEqInt(t, -1, binarySearch([]int{42}, 7))
}
func TestNegatives(t *testing.T) {
	assertEqInt(t, 1, binarySearch([]int{-10, -3, 0, 4, 9}, -3))
	assertEqInt(t, 4, binarySearch([]int{-10, -3, 0, 4, 9}, 9))
}
