fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_finds_middle_element() {
    assert_eq_val(2, binary_search(&[1, 3, 5, 7, 9], 5));
}

#[test]
fn test_finds_first_and_last() {
    assert_eq_val(0, binary_search(&[1, 3, 5, 7, 9], 1));
    assert_eq_val(4, binary_search(&[1, 3, 5, 7, 9], 9));
}

#[test]
fn test_missing_returns_minus_one() {
    assert_eq_val(-1, binary_search(&[1, 3, 5, 7, 9], 4));
    assert_eq_val(-1, binary_search(&[1, 3, 5, 7, 9], 0));
    assert_eq_val(-1, binary_search(&[1, 3, 5, 7, 9], 10));
}

#[test]
fn test_empty_and_single() {
    assert_eq_val(-1, binary_search(&[], 5));
    assert_eq_val(0, binary_search(&[42], 42));
    assert_eq_val(-1, binary_search(&[42], 7));
}

#[test]
fn test_negatives() {
    assert_eq_val(1, binary_search(&[-10, -3, 0, 4, 9], -3));
    assert_eq_val(4, binary_search(&[-10, -3, 0, 4, 9], 9));
}
