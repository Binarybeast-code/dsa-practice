from problems.num_islands import num_islands


def grid(*rows):
    return [list(r) for r in rows]


def test_empty_grid():
    assert num_islands([]) == 0


def test_all_water():
    assert num_islands(grid("000", "000")) == 0


def test_one_island():
    assert num_islands(grid("11110", "11010", "11000", "00000")) == 1


def test_three_islands():
    assert num_islands(grid("11000", "11000", "00100", "00011")) == 3


def test_diagonals_do_not_connect():
    assert num_islands(grid("101", "010", "101")) == 5


def test_snake_island():
    assert num_islands(grid("111", "001", "111", "100", "111")) == 1


def test_big_grid_no_recursion_crash():
    # 200x200 all land: a naive recursive DFS may hit Python's recursion limit.
    assert num_islands([["1"] * 200 for _ in range(200)]) == 1
