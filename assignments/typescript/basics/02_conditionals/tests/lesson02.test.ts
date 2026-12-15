const { isPositive } = require('../lesson02.ts');

test('positive number is true', () => { assertTrue(isPositive(5)); });
test('negative number is false', () => { assertFalse(isPositive(-3)); });
test('zero is false', () => { assertFalse(isPositive(0)); });
