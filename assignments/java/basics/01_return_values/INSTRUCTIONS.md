# Lesson 01: Return Values

## Goal

Write a method that **returns** a value instead of printing it.

## Instructions

In this lesson you will learn the difference between printing and returning.

### What to do

1. Open the file `Lesson01.java` in your editor
2. Find the `addNumbers(a, b)` method
3. Change it to **return** the sum instead of printing it

### Before (broken)

```java
public static int addNumbers(int a, int b) {
    System.out.println(a + b);
    return 0;
}
```

### After (correct)

```java
public static int addNumbers(int a, int b) {
    return a + b;
}
```

### Why returning matters

- **Printed output** goes to the screen and disappears
- **Returned values** can be saved, reused, and tested
- Methods that return values are more useful and testable

## Signature

```java
public static int addNumbers(int a, int b)
```

## Examples

- `addNumbers(2, 3)` returns `5`
- `addNumbers(0, 8)` returns `8`
- `addNumbers(-2, -4)` returns `-6`

## Constraints

- Return the sum of `a` and `b` as an `int`.
- Do not print the answer with `System.out.println`.

## Hints

- The method already declares `int` as its return type.
- Replace the body with a single `return` statement.

## Running the tests

Run the tests with:

```bash
ducky test
```
