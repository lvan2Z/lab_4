def fast_pow(base: int | float, exponent: int) -> int | float:
    if exponent < 0:
        if base == 0:
            raise ZeroDivisionError("zero cannot be raised to a negative power")
        return fast_pow(1 / base, -exponent)
    result: int | float = 1
    factor = base
    while exponent:
        if exponent & 1:
            result *= factor
        factor *= factor
        exponent >>= 1
    return result
