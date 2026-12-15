from binary_search import binary_search


def test_finds_middle_element():
    assert binary_search([1, 3, 5, 7, 9], 5) == 2


def test_finds_first_and_last():
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4


def test_missing_value_returns_minus_one():
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 0) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1


def test_empty_and_single():
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1


def test_negative_numbers():
    assert binary_search([-10, -3, 0, 4, 9], -3) == 1
    assert binary_search([-10, -3, 0, 4, 9], 9) == 4


def test_with_duplicates_points_at_target():
    arr = [1, 2, 2, 2, 3]
    idx = binary_search(arr, 2)
    assert 0 <= idx < len(arr)
    assert arr[idx] == 2
