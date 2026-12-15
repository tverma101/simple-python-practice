fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_basic_word() {
    assert_eq_val("olleh".to_string(), reverse_string("hello"));
    assert_eq_val("nohtyP".to_string(), reverse_string("Python"));
}

#[test]
fn test_empty_and_single() {
    assert_eq_val("".to_string(), reverse_string(""));
    assert_eq_val("a".to_string(), reverse_string("a"));
}

#[test]
fn test_palindrome() {
    assert_eq_val("racecar".to_string(), reverse_string("racecar"));
}

#[test]
fn test_spaces_and_punctuation() {
    assert_eq_val("!ereht ih".to_string(), reverse_string("hi there!"));
    assert_eq_val("dc ba".to_string(), reverse_string("ab cd"));
}

#[test]
fn test_digits() {
    assert_eq_val("54321".to_string(), reverse_string("12345"));
}
