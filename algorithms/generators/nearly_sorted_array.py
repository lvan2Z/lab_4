import random

from algorithms.generators.sorted_array import sorted_array


def nearly_sorted_array(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    result = sorted_array(size)
    if size == 0:
        return result
    swaps = max(1, size // 20)
    for _ in range(swaps):
        i = rng.randrange(size)
        j = rng.randrange(size)
        result[i], result[j] = result[j], result[i]
    return result
