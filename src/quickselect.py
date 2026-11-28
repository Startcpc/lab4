def quickselect(nums: list, k: int) -> int | float:
    """поиск k-го элемента"""
    if not isinstance(nums, list):
        raise TypeError("ожидался список")
    for num in nums:
        if not isinstance(num, (int, float)):
            raise TypeError("элементы списка должны быть числами")

    if not isinstance(k, int):
        raise TypeError("ожидалось целое число")
    if k < 1 or k > len(nums):
        raise ValueError("недопустимое значение k")

    elem = nums[len(nums) // 2]
    left = [x for x in nums if x < elem]
    center = [x for x in nums if x == elem]
    right = [x for x in nums if x > elem]

    if k <= len(left):
        return quickselect(left, k)
    if k <= len(left) + len(center):
        return elem

    return quickselect(right, k - len(left) - len(center))
