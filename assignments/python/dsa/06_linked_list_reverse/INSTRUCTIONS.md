`reverse_list(head)` — reverse the singly linked list in place and return the new head (the old tail). `head` is `None` for an empty list; return `None` then.

Keep the starter's `ListNode` class (`val`, `next`). Rewire `next` pointers; do not build a Python list of values.

1. Set `prev = None` and `curr = head`.
2. While `curr` is not `None`, save `nxt = curr.next`.
3. Point `curr.next` back to `prev`.
4. Step forward: `prev = curr`, then `curr = nxt`.
5. When `curr` runs off the end, return `prev`.

Example: `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `curr.next` before saving it loses the rest of the list.
