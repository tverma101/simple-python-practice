Implement `reverseString(s: string): string` in `reverseString.ts`, returning a new string with the characters of `s` in reverse order.

1. Copy the text with `const chars: string[] = s.split("");`.
2. Set `left = 0` and `right = chars.length - 1`.
3. While `left < right`, swap `chars[left]` and `chars[right]` using a temporary string.
4. Step inward with `left++` and `right--`.
5. Return `chars.join("")`.
6. Run `ducky test`.

Example: `reverseString("hello")` returns `"olleh"`.

Trap: Strings are immutable, so you cannot assign into `s` - swap inside the array and join a new string.
