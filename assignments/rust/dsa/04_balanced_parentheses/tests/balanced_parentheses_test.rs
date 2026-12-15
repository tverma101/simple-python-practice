fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_simple_pairs() {
    assert_eq_val(true, is_balanced("()"));
    assert_eq_val(true, is_balanced("[]"));
    assert_eq_val(true, is_balanced("{}"));
    assert_eq_val(true, is_balanced("()[]{}"));
}

#[test]
fn test_nested_correctly() {
    assert_eq_val(true, is_balanced("([{}])"));
    assert_eq_val(true, is_balanced("{[()]}"));
}

#[test]
fn test_wrong_order() {
    assert_eq_val(false, is_balanced("([)]"));
    assert_eq_val(false, is_balanced("}{"));
    assert_eq_val(false, is_balanced("][]["));
}

#[test]
fn test_unclosed_or_extra() {
    assert_eq_val(false, is_balanced("("));
    assert_eq_val(false, is_balanced(")"));
    assert_eq_val(false, is_balanced("(()"));
    assert_eq_val(false, is_balanced("())"));
}

#[test]
fn test_ignores_other_characters() {
    assert_eq_val(true, is_balanced("a(b[c]d)e"));
    assert_eq_val(true, is_balanced("hello"));
    assert_eq_val(false, is_balanced("x[y"));
}

#[test]
fn test_empty_string() {
    assert_eq_val(true, is_balanced(""));
}
