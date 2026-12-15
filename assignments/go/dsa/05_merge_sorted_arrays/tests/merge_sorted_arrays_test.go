package main

import (
	"reflect"
	"testing"
)

func assertEqInts(t *testing.T, expected []int, actual []int) {
	t.Helper()
	if !reflect.DeepEqual(expected, actual) {
		t.Fatalf("expected:<%v> but was:<%v>", expected, actual)
	}
}

func TestInterleaved(t *testing.T) {
	assertEqInts(t, []int{1, 2, 3, 4, 5, 6},
		mergeSorted([]int{1, 3, 5}, []int{2, 4, 6}))
}
func TestOneListEntirelySmaller(t *testing.T) {
	assertEqInts(t, []int{1, 2, 10, 20, 30},
		mergeSorted([]int{1, 2}, []int{10, 20, 30}))
	assertEqInts(t, []int{1, 2, 10, 20},
		mergeSorted([]int{10, 20}, []int{1, 2}))
}
func TestEmptyInputs(t *testing.T) {
	assertEqInts(t, []int{}, mergeSorted([]int{}, []int{}))
	assertEqInts(t, []int{1, 2}, mergeSorted([]int{1, 2}, []int{}))
	assertEqInts(t, []int{3, 4}, mergeSorted([]int{}, []int{3, 4}))
}
func TestDuplicatesAndNegatives(t *testing.T) {
	assertEqInts(t, []int{1, 2, 2, 2, 3},
		mergeSorted([]int{1, 2, 2}, []int{2, 3}))
	assertEqInts(t, []int{-5, -1, 0, 1, 5},
		mergeSorted([]int{-5, 0, 5}, []int{-1, 1}))
}
func TestInputsNotModified(t *testing.T) {
	a := []int{1, 3}
	b := []int{2, 4}
	mergeSorted(a, b)
	assertEqInts(t, []int{1, 3}, a)
	assertEqInts(t, []int{2, 4}, b)
}
