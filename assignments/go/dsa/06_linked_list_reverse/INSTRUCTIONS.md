Implement `reverseList(head *ListNode) *ListNode` in `linked_list_reverse.go` returning the new head of the reversed list. Keep the starter's `ListNode` struct with fields `Val int` and `Next *ListNode`; `head` may be `nil`.

1. Set `var prev *ListNode` and `curr := head`.
2. While `curr != nil`, save `nxt := curr.Next`.
3. Set `curr.Next = prev`.
4. Advance: `prev = curr`, then `curr = nxt`.
5. Return `prev` (the old tail, or `nil` for an empty list).
6. Run `ducky test`.

Example: `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`.

Trap: overwriting `curr.Next` before saving it in `nxt` loses the rest of the list.
