fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_shuffled_array() {
    let actual_vec = bubble_sort(&[5, 2, 9, 1, 7]);
    let expected_vec = vec![1, 2, 5, 7, 9];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_already_sorted_and_reversed() {
    let actual_vec = bubble_sort(&[1, 2, 3]);
    let expected_vec = vec![1, 2, 3];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = bubble_sort(&[3, 2, 1]);
    let expected_vec = vec![1, 2, 3];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_empty_and_single() {
    let actual_vec = bubble_sort(&[]);
    let expected_vec: Vec<i32> = vec![];
    assert_eq!(actual_vec, expected_vec);
    let actual_vec = bubble_sort(&[42]);
    let expected_vec = vec![42];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_duplicates_and_negatives() {
    let actual_vec = bubble_sort(&[3, -1, 3, 0, -5]);
    let expected_vec = vec![-5, -1, 0, 3, 3];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_input_not_modified() {
    let data = vec![4, 1, 3];
    let actual_vec = bubble_sort(&data);
    let expected_vec = vec![1, 3, 4];
    assert_eq!(actual_vec, expected_vec);
    let expected_data = vec![4, 1, 3];
    assert_eq!(data, expected_data);
}
