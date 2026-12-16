"""Outward-rounded products of nonnegative rational powers.

>>> product_bounds([(2, 3, 2), (4, 5, 1)], 1000)
(354, 356)
>>> product_bounds([(1, 1, 10**100)], 10**6)
(1000000, 1000000)

The return pair (l, h) means l / scale <= product <= h / scale.
Exponents are nonnegative integers. The empty product is one; zero
to the zero is one. The implementation uses integers throughout.
"""


def product_bounds(factors, scale):
    """Enclose prod((p/q)**n for p,q,n in factors) at denominator scale.

    Runtime is logarithmic in each exponent in the number of
    multiplications. Use additional guard digits for large exponents.
    Values > 1 raised to huge powers may require very large integers.
    """
    if type(scale) is not int or scale < 1:
        raise ValueError("scale must be a positive integer")

    def mul(a, b):
        return a[0] * b[0] // scale, (a[1] * b[1] + scale - 1) // scale

    acc = scale, scale
    for p, q, n in factors:
        if not all(type(v) is int for v in (p, q, n)) or p < 0 or q < 1 or n < 0:
            raise ValueError("require integer p >= 0, q > 0, n >= 0")
        power = scale * p // q, (scale * p + q - 1) // q
        while n:
            if n & 1:
                acc = mul(acc, power)
            n //= 2
            if n:
                power = mul(power, power)
    return acc
