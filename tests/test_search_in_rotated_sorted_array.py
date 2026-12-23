from solutions.search_in_rotated_sorted_array import search


def test_search_target_in_rotated_array():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_search_target_not_found():
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_search_single_element_found():
    assert search([1], 1) == 0


def test_search_single_element_not_found():
    assert search([1], 0) == -1


def test_search_unrotated_array():
    assert search([1, 2, 3, 4, 5, 6], 4) == 3


def test_search_target_in_left_sorted_half():
    assert search([6, 7, 8, 1, 2, 3, 4, 5], 7) == 1


def test_search_target_in_right_sorted_half():
    assert search([6, 7, 8, 1, 2, 3, 4, 5], 3) == 5


def test_search_empty_array():
    assert search([], 5) == -1