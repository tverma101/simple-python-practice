from bfs_grid import shortest_path

OPEN_3X3 = [
    "...",
    "...",
    "...",
]


def test_open_grid_manhattan_distance():
    assert shortest_path(OPEN_3X3, (0, 0), (2, 2)) == 4
    assert shortest_path(OPEN_3X3, (0, 0), (0, 2)) == 2


def test_same_start_and_target():
    assert shortest_path(OPEN_3X3, (1, 1), (1, 1)) == 0


def test_detour_around_wall():
    grid = [
        ".#.",
        "...",
        "...",
    ]
    # Direct route down the middle is blocked at (0, 1); go around: 4 moves.
    assert shortest_path(grid, (0, 0), (0, 2)) == 4


def test_unreachable_target():
    grid = [
        ".#.",
        "###",
        ".#.",
    ]
    assert shortest_path(grid, (0, 0), (2, 2)) == -1


def test_invalid_positions():
    assert shortest_path(OPEN_3X3, (-1, 0), (0, 0)) == -1
    assert shortest_path(OPEN_3X3, (0, 0), (3, 3)) == -1
    walled = ["#..", "...", "..."]
    assert shortest_path(walled, (0, 0), (2, 2)) == -1


def test_empty_grid():
    assert shortest_path([], (0, 0), (0, 0)) == -1
