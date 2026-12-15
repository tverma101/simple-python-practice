fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_mixed_scores_filters_and_doubles() {
    assert_eq_val(
        Ok(vec![20, 40, 10]),
        process_scores(&[10, 150, 20, 101, 5]),
    );
}

#[test]
fn test_boundary_100_kept_101_filtered() {
    assert_eq_val(Ok(vec![200]), process_scores(&[100, 101]));
    assert_eq_val(Ok(vec![0]), process_scores(&[0]));
}

#[test]
fn test_all_over_100_filtered() {
    assert_eq_val(
        Ok(Vec::<i32>::new()),
        process_scores(&[150, 200]),
    );
}

#[test]
fn test_negative_score_is_err() {
    let result = process_scores(&[5, -3, 10]);
    assert!(result.is_err());
    let err = result.expect_err("expected Err for negative score");
    assert_eq_val("negative score: -3".to_string(), err);
}

#[test]
fn test_empty_input() {
    assert_eq_val(Ok(Vec::<i32>::new()), process_scores(&[]));
}
