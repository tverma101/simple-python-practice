# Reverse String

## Goal

Return a string with its characters in reverse order.

## Signature

```java
public static String reverseString(String s)
```

## Examples

- `reverseString("hello")` returns `"olleh"`
- `reverseString("")` returns `""`
- `reverseString("racecar")` returns `"racecar"`

## Constraints

- `s` is a `String`; return a new `String`. Do not print anything.
- Handle the empty string and single-character strings.
- Strings are immutable: work on a `char[]` (via `toCharArray()`) if you need to swap positions.

## Hints

- Two pointers work well: swap the ends, then step both inward.
- Stop when the pointers meet in the middle.
- Build the result with `new String(chars)`.

## Running the tests

Run the tests with:

```bash
ducky test
```
