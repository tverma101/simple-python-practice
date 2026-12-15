interface ListNode {
  value: number;
  next: ListNode | null;
}

// head is the first node, or null. Return the new head.
// Trap: save curr.next before overwriting it.
function reverseList(head: ListNode | null): ListNode | null {
  return head;
}
module.exports = { reverseList };
