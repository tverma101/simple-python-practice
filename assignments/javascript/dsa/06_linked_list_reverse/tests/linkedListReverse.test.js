const { reverseList } = require('../linkedListReverse.js');

function build(values) {
  let head = null;
  for (let i = values.length - 1; i >= 0; i--) {
    head = { value: values[i], next: head };
  }
  return head;
}
function values(head) {
  const out = [];
  let n = head;
  let guard = 0;
  while (n !== null) {
    guard++;
    if (guard > 100) {
      throw new Error('expected:<short list> but was:<cycle?>');
    }
    out.push(n.value);
    n = n.next;
  }
  return out;
}

test('empty list', () => {
  assertEq([], values(reverseList(null)));
  assertNull(reverseList(null));
});
test('single node', () => {
  assertEq([1], values(reverseList(build([1]))));
});
test('two nodes', () => {
  assertEq([2, 1], values(reverseList(build([1, 2]))));
});
test('longer list', () => {
  assertEq([5, 4, 3, 2, 1], values(reverseList(build([1, 2, 3, 4, 5]))));
});
test('reversing twice restores', () => {
  const once = reverseList(build([1, 2, 3]));
  assertEq([1, 2, 3], values(reverseList(once)));
});
