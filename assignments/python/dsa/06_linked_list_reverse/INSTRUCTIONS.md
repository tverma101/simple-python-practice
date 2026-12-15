# Reverse Linked List

## Goal

Reverse a singly linked list **in place** by rewiring each node's `next` pointer.

## Signature

```python
def reverse_list(head):
```

## Examples

- `[1, 2, 3, 4, 5]` becomes `[5, 4, 3, 2, 1]`
- An empty list (`head` is `None`) returns `None`
- A single node list stays the same, with its `next` set to `None`

## Constraints

- Nodes are `ListNode` objects with `.val` and `.next`. The starter defines the class; keep it.
- Return the new head (the old tail). For `None`, return `None`.
- Reverse the links themselves; do not just build a Python list of values and return that.

## Hints

- Keep track of three nodes: `prev`, `curr`, and the saved `nxt`.
- Save `curr.next` before overwriting it, point `curr` back to `prev`, then step forward.
- When `curr` runs off the end, `prev` is the new head.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
