In `linkedListReverse.js`, implement `reverseList(head)` returning the new head of the reversed list, where nodes are plain objects `{ value, next }` with `next` set to `null` at the end and `head` may be `null`.

1. Set `prev = null` and `curr = head`.
2. While `curr !== null`, save `nxt = curr.next`.
3. Set `curr.next = prev`.
4. Advance with `prev = curr`, then `curr = nxt`.
5. Return `prev`, which is the old tail or `null` for an empty list.
6. Run `ducky test`.

Example: the list `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `curr.next` before saving it in `nxt` loses the rest of the list.
