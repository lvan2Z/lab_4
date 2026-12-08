def reverse_sorted_array(size: int, seed: int | None = None) -> list[int]:
    del seed
    return list(range(size - 1, -1, -1))
