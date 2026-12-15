from two_sum_sorted import two_sum_sorted


def test_basic_pair():
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([2, 7, 11, 15], 26) == (2, 3)


def test_pair_at_far_ends():
    assert two_sum_sorted([1, 2, 3, 4, 5], 6) == (0, 4)


def test_no_solution():
    assert two_sum_sorted([1, 2, 3], 100) == (-1, -1)
    assert two_sum_sorted([5, 6, 7], 4) == (-1, -1)


def test_empty_and_single():
    assert two_sum_sorted([], 0) == (-1, -1)
    assert two_sum_sorted([5], 5) == (-1, -1)


def test_negatives():
    assert two_sum_sorted([-3, 0, 4, 9], 1) == (0, 2)
    assert two_sum_sorted([-5, -1, 2, 8], -6) == (0, 1)


def test_duplicate_values():
    result = two_sum_sorted([3, 3, 4], 6)
    assert result[0] < result[1]
    assert [3, 3, 4][result[0]] + [3, 3, 4][result[1]] == 6
