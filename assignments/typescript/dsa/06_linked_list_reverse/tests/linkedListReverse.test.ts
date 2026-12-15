const { reverseList } = require('../linkedListReverse.ts');

function build(values) {
  let head = null;
  for (let i = values.length - 1; i >= 0; i--) {
    head = { value: values[i], next: head };
  }
  return head;
}

function values(head) {
  const out = [];
  let node = head;
  while (node !== null) {
    out.push(node.value);
    if (out.length > 100) {
      throw new Error("expected:<short list> but was:<cycle>");
    }
    node = node.next;
  }
  return out;
}

test('empty list', () => { assertEq([], values(reverseList(null))); });
test('single node', () => { assertEq([1], values(reverseList(build([1])))); });
test('two nodes', () => { assertEq([2, 1], values(reverseList(build([1, 2])))); });
test('longer list', () => { assertEq([5, 4, 3, 2, 1], values(reverseList(build([1, 2, 3, 4, 5])))); });
test('reversing twice restores', () => {
  const once = reverseList(build([1, 2, 3]));
  const twice = reverseList(once);
  assertEq([1, 2, 3], values(twice));
});
