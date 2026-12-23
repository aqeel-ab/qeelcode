from solutions.find_first_and_last_position import searchRange

def test_find_range_with_duplicates():
    assert searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]


def test_target_not_found():
    assert searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]


def test_find_single_occurrence():
    assert searchRange([1, 2, 3, 4, 5], 3) == [2, 2]


def test_all_elements_are_same():
    assert searchRange([2, 2, 2, 2, 2], 2) == [0, 4]


def test_empty_array():
    assert searchRange([], 0) == [-1, -1]


def test_target_at_beginning():
    assert searchRange([1, 2, 3, 4, 5], 1) == [0, 0]


def test_target_at_end():
    assert searchRange([1, 2, 3, 4, 5], 5) == [4, 4]