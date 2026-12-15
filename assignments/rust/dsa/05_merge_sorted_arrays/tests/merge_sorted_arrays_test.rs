fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_interleaved() {
    let actual_vec = merge_sorted(&[1, 3, 5], &[2, 4, 6]);
    let expected_vec = vec![1, 2, 3, 4, 5, 6];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_one_list_entirely_smaller() {
    let actual_vec = merge_sorted(&[1, 2], &[10, 20, 30]);
    let expected_vec = vec![1, 2, 10, 20, 30];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = merge_sorted(&[10, 20], &[1, 2]);
    let expected_vec = vec![1, 2, 10, 20];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_empty_inputs() {
    let actual_vec = merge_sorted(&[], &[]);
    let expected_vec: Vec<i32> = vec![];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = merge_sorted(&[1, 2], &[]);
    let expected_vec = vec![1, 2];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = merge_sorted(&[], &[3, 4]);
    let expected_vec = vec![3, 4];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_duplicates_and_negatives() {
    let actual_vec = merge_sorted(&[1, 2, 2], &[2, 3]);
    let expected_vec = vec![1, 2, 2, 2, 3];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = merge_sorted(&[-5, 0, 5], &[-1, 1]);
    let expected_vec = vec![-5, -1, 0, 1, 5];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_inputs_not_modified() {
    let a = vec![1, 3];
    let b = vec![2, 4];
    let actual_vec = merge_sorted(&a, &b);
    let expected_vec = vec![1, 2, 3, 4];
    assert_eq!(actual_vec, expected_vec);
    let expected_a = vec![1, 3];
    assert_eq!(a, expected_a);
    let expected_b = vec![2, 4];
    assert_eq!(b, expected_b);
}
