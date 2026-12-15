reverse_string(s) returns s with its characters in reverse order, as a new string. Do not print anything.

1. Convert to a list: `chars = list(s)`.
2. Set `left = 0` and `right = len(chars) - 1`.
3. While `left < right`, swap `chars[left]` and `chars[right]`.
4. Do `left += 1` and `right -= 1`.
5. Return `"".join(chars)`.

Example: `reverse_string("hello")` — swap h/o gives "oellh", swap e/l gives "olleh", pointers meet, return `"olleh"`. `reverse_string("")` returns `""`.

Trap: trying `s[0] = "x"` — Python strings are immutable, so swap in a list instead. Swapping past the middle reverses the string a second time.

Run: `ducky test` (or `python -m pytest tests/`).
