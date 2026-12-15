Implement `pub fn reverse_list(head: Option<Box<ListNode>>) -> Option<Box<ListNode>>` in `linked_list_reverse.rs` returning the new head of the reversed list.

Keep the starter node shape exactly: `pub struct ListNode { pub value: i32, pub next: Option<Box<ListNode>> }`. `head` may be `None`.

1. Set `prev = None` and keep `curr` as the moving `head`.
2. While `curr` is `Some`, take its `next` with `.take()` so you do not lose the rest.
3. Point that node's `next` at `prev`, then advance `prev` to that node.
4. Return `prev`.
5. Run `ducky test`.

Example: `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `next` before saving it with `.take()` loses the rest of the list.
