from collections.abc import Callable


def quick_sort_non_decreasing(nums: list, key: Callable | None = None) -> list:
    """быстрая сортировка по неубыванию"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")
    if key is None:
        for num in nums:
            if not isinstance(num, (int, float)):
                raise TypeError("элементы списка должны быть числами")
    if len(nums) <= 1:
        return nums.copy()

    elem = nums[len(nums) // 2] if key is None else key(nums[len(nums) // 2])
    left = [x for x in nums if (x if key is None else key(x)) < elem]
    center = [x for x in nums if (x if key is None else key(x)) == elem]
    right = [x for x in nums if (x if key is None else key(x)) > elem]

    return (
        quick_sort_non_decreasing(left, key)
        + center
        + quick_sort_non_decreasing(right, key)
    )


def quick_sort_non_increasing(nums: list, key: Callable | None = None) -> list:
    """быстрая сортировка по невозрастанию"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")
    if key is None:
        for num in nums:
            if not isinstance(num, (int, float)):
                raise TypeError("элементы списка должны быть числами")
    if len(nums) <= 1:
        return nums.copy()

    elem = nums[len(nums) // 2] if key is None else key(nums[len(nums) // 2])
    left = [x for x in nums if (x if key is None else key(x)) > elem]
    center = [x for x in nums if (x if key is None else key(x)) == elem]
    right = [x for x in nums if (x if key is None else key(x)) < elem]

    return (
        quick_sort_non_increasing(left, key)
        + center
        + quick_sort_non_increasing(right, key)
    )
