fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_basic_pair() {
    assert_eq_val((0, 1), two_sum_sorted(&[2, 7, 11, 15], 9));
    assert_eq_val((2, 3), two_sum_sorted(&[2, 7, 11, 15], 26));
}

#[test]
fn test_pair_at_far_ends() {
    assert_eq_val((0, 4), two_sum_sorted(&[1, 2, 3, 4, 5], 6));
}

#[test]
fn test_no_solution() {
    assert_eq_val((-1, -1), two_sum_sorted(&[1, 2, 3], 100));
    assert_eq_val((-1, -1), two_sum_sorted(&[5, 6, 7], 4));
}

#[test]
fn test_empty_and_single() {
    assert_eq_val((-1, -1), two_sum_sorted(&[], 0));
    assert_eq_val((-1, -1), two_sum_sorted(&[5], 5));
}

#[test]
fn test_negatives() {
    assert_eq_val((0, 2), two_sum_sorted(&[-3, 0, 4, 9], 1));
    assert_eq_val((0, 1), two_sum_sorted(&[-5, -1, 2, 8], -6));
}
