fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_adds_two_numbers() {
    assert_eq_val(5, add_numbers(2, 3));
}

#[test]
fn test_adds_zero() {
    assert_eq_val(8, add_numbers(0, 8));
}

#[test]
fn test_adds_negative_numbers() {
    assert_eq_val(-6, add_numbers(-2, -4));
}
