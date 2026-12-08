import random


def random_array(size: int, seed: int | None = None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(-10_000, 10_000) for _ in range(size)]
