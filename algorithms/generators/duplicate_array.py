import random


def array_with_duplicates(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randrange(max(1, size // 10)) for _ in range(size)]
