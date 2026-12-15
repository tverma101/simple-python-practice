fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

#[test]
fn test_open_grid_manhattan_distance() {
    let grid: Vec<&str> = vec!["...", "...", "..."];
    assert_eq_val(4, shortest_path(&grid, 0, 0, 2, 2));
    assert_eq_val(2, shortest_path(&grid, 0, 0, 0, 2));
}

#[test]
fn test_same_start_and_target() {
    let grid: Vec<&str> = vec!["...", "...", "..."];
    assert_eq_val(0, shortest_path(&grid, 1, 1, 1, 1));
}

#[test]
fn test_detour_around_wall() {
    let grid: Vec<&str> = vec![".#.", "...", "..."];
    assert_eq_val(4, shortest_path(&grid, 0, 0, 0, 2));
}

#[test]
fn test_unreachable_target() {
    let grid: Vec<&str> = vec![".#.", "###", ".#."];
    assert_eq_val(-1, shortest_path(&grid, 0, 0, 2, 2));
}

#[test]
fn test_invalid_positions() {
    let grid: Vec<&str> = vec!["...", "...", "..."];
    assert_eq_val(-1, shortest_path(&grid, -1, 0, 0, 0));
    assert_eq_val(-1, shortest_path(&grid, 0, 0, 3, 3));
    let walled: Vec<&str> = vec!["#..", "...", "..."];
    assert_eq_val(-1, shortest_path(&walled, 0, 0, 2, 2));
}

#[test]
fn test_empty_grid() {
    assert_eq_val(-1, shortest_path(&[], 0, 0, 0, 0));
}
