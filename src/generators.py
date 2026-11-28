from random import Random


def generate_random(n: int, seed=None) -> list:
    """случайный список"""
    rng = Random(seed)
    return [rng.randint(-1000, 1000) for i in range(n)]


def generate_sorted(n: int) -> list:
    """отсортированный список"""
    return list(range(n))


def generate_reversed(n: int) -> list:
    """обратно отсортированный список"""
    return list(range(n - 1, -1, -1))


def generate_nearly_sorted(n: int, seed=None) -> list:
    """почти отсортированный список"""
    rng = Random(seed)
    nums = list(range(n))

    if n > 1:
        i = rng.randint(0, n - 2)
        nums[i], nums[i + 1] = nums[i + 1], nums[i]

    return nums


def generate_duplicates(n: int, seed=None) -> list:
    """список с большим количеством дубликатов"""
    rng = Random(seed)
    return [rng.randint(0, 4) for i in range(n)]
