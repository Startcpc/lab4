def quick_sort_non_decreasing(nums: list) -> list:
    """быстрая сортировка по неубыванию"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")
    for num in nums:
        if not isinstance(num, (int, float)):
            raise TypeError("элементы списка должны быть числами")
    if len(nums) <= 1:
        return nums

    elem = nums[len(nums) // 2]
    left = [x for x in nums if x < elem]
    center = [x for x in nums if x == elem]
    right = [x for x in nums if x > elem]
    return quick_sort_non_decreasing(left) + center + quick_sort_non_decreasing(right)


def quick_sort_non_increasing(nums: list) -> list:
    """быстрая сортировка по невозрастанию"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")
    for num in nums:
        if not isinstance(num, (int, float)):
            raise TypeError("элементы списка должны быть числами")
    if len(nums) <= 1:
        return nums

    elem = nums[len(nums) // 2]
    left = [x for x in nums if x > elem]
    center = [x for x in nums if x == elem]
    right = [x for x in nums if x < elem]
    return quick_sort_non_increasing(left) + center + quick_sort_non_increasing(right)
