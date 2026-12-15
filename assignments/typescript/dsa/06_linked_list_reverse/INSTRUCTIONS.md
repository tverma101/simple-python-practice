Implement `reverseList(head: ListNode | null): ListNode | null` in `linkedListReverse.ts`, returning the new head of the reversed list. Keep the starter `ListNode` interface (`value`, `next`); `head` may be `null`.

1. Set `prev = null` and `curr = head`.
2. While `curr !== null`, save `nxt = curr.next`.
3. Set `curr.next = prev`.
4. Advance: `prev = curr`, then `curr = nxt`.
5. Return `prev` (the old tail, or `null` for an empty list).
6. Run `ducky test`.

Example: `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `curr.next` before saving it in `nxt` loses the rest of the list.
