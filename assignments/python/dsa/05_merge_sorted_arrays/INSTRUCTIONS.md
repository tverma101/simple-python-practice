`merge_sorted(a, b)` — return a **new** ascending list merging sorted `a` and `b`. Do not modify `a` or `b`.

Both inputs are sorted ascending and may be empty.

1. Start with `i = j = 0` and `result = []`.
2. While both lists have elements left, append the smaller of `a[i]` and `b[j]`.
3. Advance only the index you took from.
4. When one list runs out, append the rest of the other list (`result.extend(a[i:])` or `result.extend(b[j:])`).
5. Return `result`.

Example: `merge_sorted([1, 3, 5], [2, 4, 6])` returns `[1, 2, 3, 4, 5, 6]`.

Trap: forgetting step 4 drops the leftover tail of the longer list.
