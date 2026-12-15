Implement `public static ListNode LinkedListReverse.reverseList(ListNode head)` returning the new head of the reversed list.

Keep the starter's nested `LinkedListReverse.ListNode` class (`val`, `next`); tests build nodes with it. `head` may be `null`.

1. Set `prev = null` and `curr = head`.
2. While `curr != null`, save `nxt = curr.next`.
3. Set `curr.next = prev`.
4. Advance: `prev = curr`, then `curr = nxt`.
5. Return `prev` (the old tail, or `null` for an empty list).

Example: `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `curr.next` before saving it in `nxt` loses the rest of the list.

Run: `ducky test`
