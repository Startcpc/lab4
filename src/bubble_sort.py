def bubble_sort_non_decreasing(nums: list) -> list:
    """Квадратичная сортировка пузырьком по неубыванию"""
    if not isinstance(nums,list):
        raise TypeError("ожидался список")
    for num in nums:
        if not isinstance(num, (int, float)):
            raise TypeError("элементы списка должны быть числами")
    for x in range(len(nums) - 1):
        for y in range(len(nums) - 1 - x):
            if nums[y] > nums[y+1]:
                nums[y], nums[y+1] = nums[y+1],nums[y]
    return nums

def bubble_sort_non_increasing(nums: list) -> list:
    """Квадратичная сортировка пузырьком по невозрастанию"""
    if not isinstance(nums,list):
        raise TypeError("ожидался список")
    for num in nums:
        if not isinstance(num, (int, float)):
            raise TypeError("элементы списка должны быть числами")
    for x in range(len(nums) - 1):
        for y in range(len(nums) - 1 - x):
            if nums[y] < nums[y+1]:
                nums[y], nums[y+1] = nums[y+1],nums[y]
    return nums
