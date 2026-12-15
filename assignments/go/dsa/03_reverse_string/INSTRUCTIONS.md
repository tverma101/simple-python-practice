Implement `reverseString(s string) string` in `reverse_string.go` to return a new `string` with the characters of `s` in reverse order.

1. Copy the text with `runes := []rune(s)`.
2. Set `left = 0` and `right = len(runes) - 1`.
3. While `left < right`, swap `runes[left]` and `runes[right]` using a temporary `rune`.
4. Step inward with `left++` and `right--`.
5. Return `string(runes)`.
6. Run `ducky test`.

Example: `reverseString("hello")` returns `"olleh"`.

Trap: strings are immutable, so you cannot assign into `s` - swap inside the `[]rune` and convert back with `string(runes)`.
