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

func TestSimplePairs(t *testing.T) {
	assertTrue(t, isBalanced("()"))
	assertTrue(t, isBalanced("[]"))
	assertTrue(t, isBalanced("{}"))
	assertTrue(t, isBalanced("()[]{}"))
}
func TestNestedCorrectly(t *testing.T) {
	assertTrue(t, isBalanced("([{}])"))
	assertTrue(t, isBalanced("{[()]}"))
}
func TestWrongOrder(t *testing.T) {
	assertFalse(t, isBalanced("([)]"))
	assertFalse(t, isBalanced("}{"))
	assertFalse(t, isBalanced("][]["))
}
func TestUnclosedOrExtra(t *testing.T) {
	assertFalse(t, isBalanced("("))
	assertFalse(t, isBalanced(")"))
	assertFalse(t, isBalanced("(()"))
	assertFalse(t, isBalanced("())"))
}
func TestIgnoresOtherCharacters(t *testing.T) {
	assertTrue(t, isBalanced("a(b[c]d)e"))
	assertTrue(t, isBalanced("hello"))
	assertFalse(t, isBalanced("x[y"))
}
func TestEmptyString(t *testing.T) {
	assertTrue(t, isBalanced(""))
}
