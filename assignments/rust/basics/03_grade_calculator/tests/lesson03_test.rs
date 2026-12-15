fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_is_valid_grade() {
    assert_eq_val(true, is_valid_grade(0));
    assert_eq_val(true, is_valid_grade(59));
    assert_eq_val(true, is_valid_grade(100));
    assert_eq_val(false, is_valid_grade(-1));
    assert_eq_val(false, is_valid_grade(101));
}

#[test]
fn test_all_grades_valid() {
    assert_eq_val(true, all_grades_valid(90, 80, 70));
    assert_eq_val(true, all_grades_valid(0, 50, 100));
    assert_eq_val(false, all_grades_valid(-1, 80, 70));
    assert_eq_val(false, all_grades_valid(90, 101, 70));
    assert_eq_val(false, all_grades_valid(90, 80, 150));
}

#[test]
fn test_calculate_average() {
    assert_eq_val(80.0, calculate_average(90, 80, 70));
    assert_eq_val(100.0, calculate_average(100, 100, 100));
    assert_eq_val(0.0, calculate_average(0, 0, 0));
    assert_eq_val(50.0, calculate_average(55, 45, 50));
}

#[test]
fn test_get_letter_grade() {
    assert_eq_val("A".to_string(), get_letter_grade(100.0));
    assert_eq_val("A".to_string(), get_letter_grade(90.0));
    assert_eq_val("B".to_string(), get_letter_grade(89.0));
    assert_eq_val("B".to_string(), get_letter_grade(80.0));
    assert_eq_val("C".to_string(), get_letter_grade(79.0));
    assert_eq_val("C".to_string(), get_letter_grade(70.0));
    assert_eq_val("D".to_string(), get_letter_grade(69.0));
    assert_eq_val("D".to_string(), get_letter_grade(60.0));
    assert_eq_val("F".to_string(), get_letter_grade(59.0));
    assert_eq_val("F".to_string(), get_letter_grade(0.0));
}

#[test]
fn test_get_pass_status() {
    assert_eq_val("Pass".to_string(), get_pass_status("A"));
    assert_eq_val("Pass".to_string(), get_pass_status("B"));
    assert_eq_val("Pass".to_string(), get_pass_status("C"));
    assert_eq_val("Pass".to_string(), get_pass_status("D"));
    assert_eq_val("Fail".to_string(), get_pass_status("F"));
}

#[test]
fn test_get_result_message() {
    assert_eq_val(
        "You passed. You can go to Disney World!".to_string(),
        get_result_message("Pass"),
    );
    assert_eq_val(
        "You failed. You must go to summer school.".to_string(),
        get_result_message("Fail"),
    );
}

#[test]
fn test_get_summer_school_classes() {
    assert_eq_val(0, get_summer_school_classes(95.0, "Pass"));
    assert_eq_val(0, get_summer_school_classes(60.0, "Pass"));
    assert_eq_val(1, get_summer_school_classes(59.0, "Fail"));
    assert_eq_val(1, get_summer_school_classes(50.0, "Fail"));
    assert_eq_val(2, get_summer_school_classes(49.0, "Fail"));
    assert_eq_val(2, get_summer_school_classes(40.0, "Fail"));
    assert_eq_val(3, get_summer_school_classes(39.0, "Fail"));
    assert_eq_val(3, get_summer_school_classes(30.0, "Fail"));
    assert_eq_val(4, get_summer_school_classes(29.0, "Fail"));
    assert_eq_val(4, get_summer_school_classes(0.0, "Fail"));
}
