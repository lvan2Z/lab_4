from collections.abc import Callable, Iterable
from typing import Any

from algorithms.benchmark.timing import benchmark
from algorithms.generators.duplicate_array import array_with_duplicates
from algorithms.generators.nearly_sorted_array import nearly_sorted_array
from algorithms.generators.random_array import random_array
from algorithms.generators.reverse_sorted_array import reverse_sorted_array
from algorithms.generators.sorted_array import sorted_array
from algorithms.bubble_sort import bubble_sort
from algorithms.merge_sort import merge_sort


def run_benchmark(
    algorithms: dict[str, Callable[[list[Any]], list[Any]]] | None = None,
    sizes: Iterable[int] = (100, 1_000, 10_000),
    repeats: int = 5,
    seed: int = 42,
) -> list[dict[str, Any]]:
    algorithms = algorithms or {
        "bubble": bubble_sort,
        "merge": merge_sort,
    }
    generators = (
        ("random", lambda size: random_array(size, seed)),
        ("sorted", sorted_array),
        ("reverse", reverse_sorted_array),
        ("nearly_sorted", lambda size: nearly_sorted_array(size, seed)),
        ("duplicates", lambda size: array_with_duplicates(size, seed)),
    )
    rows = []
    for size in sizes:
        for generator_name, generator in generators:
            values = generator(size)
            for name, function in algorithms.items():
                if size > 1_000 and name == "bubble":
                    continue
                elapsed = benchmark(function, values, repeats)
                rows.append({
                    "size": size,
                    "generator": generator_name,
                    "algorithm": name,
                    "seconds": elapsed,
                })
    return rows
