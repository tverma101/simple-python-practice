from sorting_basics import bubble_sort


def test_shuffled_list():
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]


def test_already_sorted_and_reversed():
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]


def test_empty_and_single():
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]


def test_duplicates_and_negatives():
    assert bubble_sort([3, -1, 3, 0, -5]) == [-5, -1, 0, 3, 3]


def test_input_not_modified():
    data = [4, 1, 3]
    result = bubble_sort(data)
    assert result == [1, 3, 4]
    assert data == [4, 1, 3]
    assert result is not data
