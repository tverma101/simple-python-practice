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

func TestSquaresInOrder(t *testing.T) {
	assertEqInts(t, []int{1, 4, 9, 16}, runWorkers([]int{1, 2, 3, 4}, 2))
}
func TestEmptyJobs(t *testing.T) {
	assertEqInts(t, []int{}, runWorkers([]int{}, 3))
}
func TestMoreWorkersThanJobs(t *testing.T) {
	assertEqInts(t, []int{25}, runWorkers([]int{5}, 4))
	assertEqInts(t, []int{4, 9}, runWorkers([]int{2, 3}, 8))
}
func TestSingleWorkerPreservesOrder(t *testing.T) {
	assertEqInts(t, []int{9, 1, 4, 0},
		runWorkers([]int{3, 1, 2, 0}, 1))
}
func TestNegativesAndDuplicates(t *testing.T) {
	assertEqInts(t, []int{9, 9, 16},
		runWorkers([]int{-3, 3, -4}, 2))
}
