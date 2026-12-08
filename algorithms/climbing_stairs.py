def climbing_stairs(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1
    a, b = 1, 1
    for _ in range(1, n):
        a, b = b, a + b
    return b
