from pytest import raises

from src.bubble_sort import bubble_sort_non_decreasing, bubble_sort_non_increasing
from src.generators import generate_duplicates, generate_nearly_sorted, generate_random
from src.quick_sort import quick_sort_non_decreasing, quick_sort_non_increasing
from src.stack import Stack


def test_sorting():
    """проверка сортировок"""
    tests = [
        [],
        [67],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 1, 3, 2, 1],
        [-5, 0, -2, 7, -9],
    ]
    for nums in tests:
        assert bubble_sort_non_decreasing(nums.copy()) == sorted(nums)
        assert bubble_sort_non_increasing(nums.copy()) == sorted(nums, reverse=True)
        assert quick_sort_non_decreasing(nums.copy()) == sorted(nums)
        assert quick_sort_non_increasing(nums.copy()) == sorted(nums, reverse=True)


def test_seed():
    """проверка генераторов"""
    assert generate_random(100, 67) == generate_random(100, 67)
    assert generate_nearly_sorted(100, 52) == generate_nearly_sorted(100, 52)
    assert generate_duplicates(100, 67) == generate_duplicates(100, 67)


def test_empty_stack():
    """проверка ошибки пустого стека"""
    stack = Stack()
    with raises(IndexError):
        stack.pop()
    with raises(IndexError):
        stack.peek()
