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

func buildList(values []int) *ListNode {
	var head *ListNode
	for i := len(values) - 1; i >= 0; i-- {
		head = &ListNode{Val: values[i], Next: head}
	}
	return head
}

func listValues(head *ListNode) []int {
	out := []int{}
	for n := head; n != nil; n = n.Next {
		out = append(out, n.Val)
		if len(out) > 100 {
			// cycle guard: fail via DeepEqual mismatch on a long list
			break
		}
	}
	return out
}

func TestEmptyList(t *testing.T) {
	assertEqInts(t, []int{}, listValues(reverseList(nil)))
}
func TestSingleNode(t *testing.T) {
	assertEqInts(t, []int{1}, listValues(reverseList(buildList([]int{1}))))
}
func TestTwoNodes(t *testing.T) {
	assertEqInts(t, []int{2, 1}, listValues(reverseList(buildList([]int{1, 2}))))
}
func TestLongerList(t *testing.T) {
	assertEqInts(t, []int{5, 4, 3, 2, 1},
		listValues(reverseList(buildList([]int{1, 2, 3, 4, 5}))))
}
func TestReversingTwiceRestores(t *testing.T) {
	once := reverseList(buildList([]int{1, 2, 3}))
	twice := reverseList(once)
	assertEqInts(t, []int{1, 2, 3}, listValues(twice))
}
func TestLiteralChain(t *testing.T) {
	head := &ListNode{Val: 1, Next: &ListNode{Val: 2, Next: &ListNode{Val: 3}}}
	assertEqInts(t, []int{3, 2, 1}, listValues(reverseList(head)))
}
