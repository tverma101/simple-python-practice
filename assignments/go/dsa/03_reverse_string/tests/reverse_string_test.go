package main

import "testing"

func assertEqString(t *testing.T, expected string, actual string) {
	t.Helper()
	if expected != actual {
		t.Fatalf("expected:<%s> but was:<%s>", expected, actual)
	}
}

func TestBasicWord(t *testing.T) {
	assertEqString(t, "olleh", reverseString("hello"))
	assertEqString(t, "nohtyP", reverseString("Python"))
}
func TestEmptyAndSingle(t *testing.T) {
	assertEqString(t, "", reverseString(""))
	assertEqString(t, "a", reverseString("a"))
}
func TestPalindrome(t *testing.T) {
	assertEqString(t, "racecar", reverseString("racecar"))
}
func TestSpacesAndPunctuation(t *testing.T) {
	assertEqString(t, "!ereht ih", reverseString("hi there!"))
	assertEqString(t, "dc ba", reverseString("ab cd"))
}
func TestDigits(t *testing.T) {
	assertEqString(t, "54321", reverseString("12345"))
}
