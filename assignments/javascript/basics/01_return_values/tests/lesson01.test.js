const { addNumbers } = require('../lesson01.js');

test('adds two numbers', () => { assertEq(5, addNumbers(2, 3)); });
test('adds zero', () => { assertEq(8, addNumbers(0, 8)); });
test('adds negative numbers', () => { assertEq(-6, addNumbers(-2, -4)); });
