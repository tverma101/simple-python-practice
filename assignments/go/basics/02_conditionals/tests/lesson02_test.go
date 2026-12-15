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

func TestPositive(t *testing.T) { assertTrue(t, isPositive(5)) }
func TestNegative(t *testing.T) { assertFalse(t, isPositive(-3)) }
func TestZero(t *testing.T)     { assertFalse(t, isPositive(0)) }
func TestSmallValues(t *testing.T) {
	assertTrue(t, isPositive(1))
	assertFalse(t, isPositive(-1))
}
