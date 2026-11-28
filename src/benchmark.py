from csv import writer
from time import perf_counter

from .bubble_sort import bubble_sort_non_decreasing, bubble_sort_non_increasing
from .generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from .quick_sort import quick_sort_non_decreasing, quick_sort_non_increasing


def benchmark():
    """измерение скорости сортировок"""
    sizes = [100, 1000, 10000]
    with open("benchmark.csv", "w", newline="") as file:
        table = writer(file)
        table.writerow(["sort", "dataset", "size", "time"])
        for n in sizes:
            datasets = {
                "random": generate_random(n, 67),
                "sorted": generate_sorted(n),
                "reversed": generate_reversed(n),
                "nearly_sorted": generate_nearly_sorted(n, 52),
                "duplicates": generate_duplicates(n, 67),
            }

            for name, nums in datasets.items():
                bubble_non_decreasing = 0
                bubble_non_increasing = 0
                quick_non_decreasing = 0
                quick_non_increasing = 0

                for i in range(5):
                    data = nums.copy()
                    start = perf_counter()
                    bubble_sort_non_decreasing(data)
                    bubble_non_decreasing += perf_counter() - start

                    data = nums.copy()
                    start = perf_counter()
                    bubble_sort_non_increasing(data)
                    bubble_non_increasing += perf_counter() - start

                    data = nums.copy()
                    start = perf_counter()
                    quick_sort_non_decreasing(data)
                    quick_non_decreasing += perf_counter() - start

                    data = nums.copy()
                    start = perf_counter()
                    quick_sort_non_increasing(data)
                    quick_non_increasing += perf_counter() - start

                table.writerow(
                    ["bubble_non_decreasing", name, n, bubble_non_decreasing / 5]
                )
                table.writerow(
                    ["bubble_non_increasing", name, n, bubble_non_increasing / 5]
                )
                table.writerow(
                    ["quick_non_decreasing", name, n, quick_non_decreasing / 5]
                )
                table.writerow(
                    ["quick_non_increasing", name, n, quick_non_increasing / 5]
                )


if __name__ == "__main__":
    benchmark()
