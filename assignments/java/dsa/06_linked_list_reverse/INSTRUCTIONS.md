# Reverse Linked List

## Goal

Reverse a singly linked list **in place** by rewiring each node's `next` pointer.

## Signature

```java
public static ListNode reverseList(ListNode head)
```

## Examples

- `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`
- An empty list (`head` is `null`) returns `null`
- A single node list stays the same, with its `next` set to `null`

## Constraints

- Nodes are `LinkedListReverse.ListNode` objects with fields `val` and `next`. The starter defines the nested class; keep it.
- Return the new head (the old tail). For `null`, return `null`.
- Reverse the links themselves; do not just collect values into an array.

## Hints

- Keep track of three nodes: `prev`, `curr`, and the saved `nxt`.
- Save `curr.next` before overwriting it, point `curr` back to `prev`, then step forward.
- When `curr` runs off the end, `prev` is the new head.

## Running the tests

Run the tests with:

```bash
ducky test
```
