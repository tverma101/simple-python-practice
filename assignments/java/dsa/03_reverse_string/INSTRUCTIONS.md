In `ReverseString.reverseString(String s)`, return a new `String` with the characters of `s` in reverse order.

1. Copy the text with `char[] chars = s.toCharArray();`.
2. Set `left = 0` and `right = chars.length - 1`.
3. While `left < right`, swap `chars[left]` and `chars[right]` using a temporary `char`.
4. Step inward with `left++` and `right--`.
5. Return `new String(chars)`.
6. Run `ducky test`.

Example: `reverseString("hello")` returns `"olleh"`.

Trap: Strings are immutable, so you cannot assign into `s` — swap inside the `char[]` and build a new `String`.
