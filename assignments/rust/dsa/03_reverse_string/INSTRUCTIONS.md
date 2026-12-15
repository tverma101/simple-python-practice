Implement `pub fn reverse_string(s: &str) -> String` in `reverse_string.rs` to return `s` with characters in reverse order.

1. Reverse the chars: `s.chars().rev().collect()`.
2. Return that new `String`.
3. Run `ducky test`.

Example: `reverse_string("hello")` returns `"olleh"`.

Trap: strings are immutable — do not try to index-assign into `s`; build a new `String` from reversed chars.
