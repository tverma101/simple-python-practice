fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_positive() {
    assert_eq_val(true, is_positive(5));
}

#[test]
fn test_negative() {
    assert_eq_val(false, is_positive(-3));
}

#[test]
fn test_zero() {
    assert_eq_val(false, is_positive(0));
}
