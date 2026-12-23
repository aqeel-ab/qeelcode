
from solutions.search_insert_position import searchInsert


def test_target_exists():
    assert searchInsert([1, 3, 5, 6], 5) == 2


def test_target_inserted_in_middle():
    assert searchInsert([1, 3, 5, 6], 2) == 1


def test_target_inserted_at_end():
    assert searchInsert([1, 3, 5, 6], 7) == 4


def test_target_inserted_at_beginning():
    assert searchInsert([1, 3, 5, 6], 0) == 0


def test_single_element_array():
    assert searchInsert([5], 5) == 0


def test_empty_array():
    assert searchInsert([], 5) == 0


def test_target_in_array_with_duplicates():
    assert searchInsert([1, 3, 3, 5, 6], 3) in [1, 2]
