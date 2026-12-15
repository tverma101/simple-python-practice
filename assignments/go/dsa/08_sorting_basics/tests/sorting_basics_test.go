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

func TestShuffledArray(t *testing.T) {
	assertEqInts(t, []int{1, 2, 5, 7, 9}, bubbleSort([]int{5, 2, 9, 1, 7}))
}
func TestAlreadySortedAndReversed(t *testing.T) {
	assertEqInts(t, []int{1, 2, 3}, bubbleSort([]int{1, 2, 3}))
	assertEqInts(t, []int{1, 2, 3}, bubbleSort([]int{3, 2, 1}))
}
func TestEmptyAndSingle(t *testing.T) {
	assertEqInts(t, []int{}, bubbleSort([]int{}))
	assertEqInts(t, []int{42}, bubbleSort([]int{42}))
}
func TestDuplicatesAndNegatives(t *testing.T) {
	assertEqInts(t, []int{-5, -1, 0, 3, 3}, bubbleSort([]int{3, -1, 3, 0, -5}))
}
func TestInputNotModified(t *testing.T) {
	data := []int{4, 1, 3}
	result := bubbleSort(data)
	assertEqInts(t, []int{1, 3, 4}, result)
	assertEqInts(t, []int{4, 1, 3}, data)
	if len(result) > 0 && len(data) > 0 && &result[0] == &data[0] {
		t.Fatalf("expected:<new slice> but was:<same slice>")
	}
}
