from collections.abc import Callable


def bubble_sort_non_decreasing(nums: list, key: Callable | None = None) -> list:
    """квадратичная сортировка пузырьком по неубыванию с key"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")

    if key is None:
        for num in nums:
            if not isinstance(num, (int, float)):
                raise TypeError("элементы списка должны быть числами")

    for x in range(len(nums) - 1):
        for y in range(len(nums) - 1 - x):
            a = nums[y] if key is None else key(nums[y])
            b = nums[y + 1] if key is None else key(nums[y + 1])
            if a > b:
                nums[y], nums[y + 1] = nums[y + 1], nums[y]

    return nums


def bubble_sort_non_increasing(nums: list, key: Callable | None = None) -> list:
    """квадратичная сортировка пузырьком по невозрастанию с key"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")

    if key is None:
        for num in nums:
            if not isinstance(num, (int, float)):
                raise TypeError("элементы списка должны быть числами")
    for x in range(len(nums) - 1):
        for y in range(len(nums) - 1 - x):
            a = nums[y] if key is None else key(nums[y])
            b = nums[y + 1] if key is None else key(nums[y + 1])
            if a < b:
                nums[y], nums[y + 1] = nums[y + 1], nums[y]

    return nums
