def gcd_iteratively(m: int, n: int) -> int:
    """итеративное вычисление нод"""
    if not isinstance(m, int) or not isinstance(n, int):
        raise TypeError("ожидались целые числа")
    if m < 0 or n < 0:
        raise ValueError("числа должны быть неотрицательными")

    while n != 0:
        r = m % n
        m = n
        n = r
    return m


def gcd_recursively(m: int, n: int) -> int:
    """рекурсивное вычисление нод"""
    if not isinstance(m, int) or not isinstance(n, int):
        raise TypeError("ожидались целые числа")
    if m < 0 or n < 0:
        raise ValueError("числа должны быть неотрицательными")

    if n == 0:
        return m
    return gcd_recursively(n, m % n)
