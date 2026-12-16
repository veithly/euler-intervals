# Rational product bounds

Enclose a product of nonnegative rational powers by integers at one chosen
denominator. Pure Python 3, no dependencies. The output bounds are rigorous,
not necessarily the tightest possible at that denominator.

>>> from euler_intervals import product_bounds
>>> product_bounds([(2, 5, 2), (1, 3, 1)], 1000)
(53, 54)
>>> product_bounds([(1, 2, 4)], 256)
(16, 16)

Each triple is numerator, positive denominator, nonnegative integral
exponent. Scale is a positive integer. Use extra guard digits as repeated
squaring can amplify initial rounding, especially for huge exponents.
Both endpoints are rounded outwards after each multiplication; nonnegative
factors ensure the interval remains valid. Products above one can grow
without bound in memory. This library does not bound the uncomputed tail
of an infinite product.

Test with `python -m unittest` and
`python -m doctest README.md euler_intervals.py`. MIT licensed.
