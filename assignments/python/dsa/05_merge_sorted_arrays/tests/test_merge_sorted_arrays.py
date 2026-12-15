from merge_sorted_arrays import merge_sorted


def test_interleaved():
    assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]


def test_one_list_entirely_smaller():
    assert merge_sorted([1, 2], [10, 20, 30]) == [1, 2, 10, 20, 30]
    assert merge_sorted([10, 20], [1, 2]) == [1, 2, 10, 20]


def test_empty_inputs():
    assert merge_sorted([], []) == []
    assert merge_sorted([1, 2], []) == [1, 2]
    assert merge_sorted([], [3, 4]) == [3, 4]


def test_duplicates_and_negatives():
    assert merge_sorted([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]
    assert merge_sorted([-5, 0, 5], [-1, 1]) == [-5, -1, 0, 1, 5]


def test_inputs_not_modified():
    a = [1, 3]
    b = [2, 4]
    merge_sorted(a, b)
    assert a == [1, 3]
    assert b == [2, 4]
