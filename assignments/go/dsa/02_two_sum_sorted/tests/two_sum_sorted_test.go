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

func TestBasicPair(t *testing.T) {
	assertEqInts(t, []int{0, 1}, twoSumSorted([]int{2, 7, 11, 15}, 9))
	assertEqInts(t, []int{2, 3}, twoSumSorted([]int{2, 7, 11, 15}, 26))
}
func TestPairAtFarEnds(t *testing.T) {
	assertEqInts(t, []int{0, 4}, twoSumSorted([]int{1, 2, 3, 4, 5}, 6))
}
func TestNoSolution(t *testing.T) {
	assertEqInts(t, []int{-1, -1}, twoSumSorted([]int{1, 2, 3}, 100))
	assertEqInts(t, []int{-1, -1}, twoSumSorted([]int{5, 6, 7}, 4))
}
func TestEmptyAndSingle(t *testing.T) {
	assertEqInts(t, []int{-1, -1}, twoSumSorted([]int{}, 0))
	assertEqInts(t, []int{-1, -1}, twoSumSorted([]int{5}, 5))
}
func TestNegatives(t *testing.T) {
	assertEqInts(t, []int{0, 2}, twoSumSorted([]int{-3, 0, 4, 9}, 1))
	assertEqInts(t, []int{0, 1}, twoSumSorted([]int{-5, -1, 2, 8}, -6))
}
