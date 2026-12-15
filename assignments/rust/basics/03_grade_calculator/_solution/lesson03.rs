pub fn is_valid_grade(grade: i32) -> bool {
    grade >= 0 && grade <= 100
}

pub fn all_grades_valid(grade1: i32, grade2: i32, grade3: i32) -> bool {
    is_valid_grade(grade1) && is_valid_grade(grade2) && is_valid_grade(grade3)
}

pub fn calculate_average(grade1: i32, grade2: i32, grade3: i32) -> f64 {
    (grade1 + grade2 + grade3) as f64 / 3.0
}

pub fn get_letter_grade(average: f64) -> String {
    if average > 89.0 {
        "A".to_string()
    } else if average > 79.0 {
        "B".to_string()
    } else if average > 69.0 {
        "C".to_string()
    } else if average > 59.0 {
        "D".to_string()
    } else {
        "F".to_string()
    }
}

pub fn get_pass_status(letter_grade: &str) -> String {
    if letter_grade == "F" {
        "Fail".to_string()
    } else {
        "Pass".to_string()
    }
}

pub fn get_result_message(status: &str) -> String {
    if status == "Pass" {
        "You passed. You can go to Disney World!".to_string()
    } else {
        "You failed. You must go to summer school.".to_string()
    }
}

pub fn get_summer_school_classes(average: f64, status: &str) -> i32 {
    if status == "Pass" {
        0
    } else if average > 49.0 {
        1
    } else if average > 39.0 {
        2
    } else if average > 29.0 {
        3
    } else {
        4
    }
}
