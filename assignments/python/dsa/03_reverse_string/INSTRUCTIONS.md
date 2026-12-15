# Reverse String

## Goal

Return a string with its characters in reverse order.

## Signature

```python
def reverse_string(s):
```

## Examples

- `reverse_string("hello")` returns `"olleh"`
- `reverse_string("")` returns `""`
- `reverse_string("racecar")` returns `"racecar"`

## Constraints

- `s` is a string; return a new string. Do not print anything.
- Handle the empty string and single-character strings.
- Strings are immutable in Python: build a list of characters if you need to swap positions.

## Hints

- Two pointers work well: swap the ends, then step both inward.
- Stop when the pointers meet in the middle.
- Join the characters back into a string with `"".join(...)`.

## Running the tests

Run the tests with:

```bash
ducky test
```

Or directly with pytest:

```bash
python -m pytest tests/
```
