const { reverseString } = require('../reverseString.js');

test('basic word', () => {
  assertEq("olleh", reverseString("hello"));
  assertEq("nohtyP", reverseString("Python"));
});
test('empty and single', () => {
  assertEq("", reverseString(""));
  assertEq("a", reverseString("a"));
});
test('palindrome', () => {
  assertEq("racecar", reverseString("racecar"));
});
test('spaces and punctuation', () => {
  assertEq("!ereht ih", reverseString("hi there!"));
  assertEq("dc ba", reverseString("ab cd"));
});
test('digits', () => {
  assertEq("54321", reverseString("12345"));
});
