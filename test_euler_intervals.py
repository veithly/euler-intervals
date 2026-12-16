import unittest
from fractions import Fraction
from math import prod
from random import Random

from euler_intervals import product_bounds


class Accuracy(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(product_bounds([(3, 2, 2)], 100), (225, 225))
        self.assertEqual(product_bounds([(0, 1, 0)], 3), (3, 3))
        self.assertEqual(product_bounds([(0, 7, 5)], 3), (0, 0))
        self.assertEqual(product_bounds([], 4), (4, 4))

    def test_rejections(self):
        for t in ((-1, 2, 3), (1, 0, 2), (2, 3, -1), (1.5, 2, 1), (True, 2, 1)):
            with self.assertRaises(ValueError):
                product_bounds([t], 7)
        for s in (0, -1, 3.5, True):
            with self.assertRaises(ValueError):
                product_bounds([], s)

    def test_large_exponent(self):
        n = 10**120
        scale = n**3
        lo, hi = product_bounds([(n-1, n, n)], scale)
        self.assertLess(36 * scale, 100 * lo)
        self.assertLess(100 * hi, 37 * scale)

    def test_exact_reference(self):
        r = Random(378)
        for _ in range(2000):
            s = r.randrange(1, 10**15)
            rows = [(r.randrange(20), r.randrange(1, 22), r.randrange(15))
                    for _ in range(r.randrange(10))]
            exact = s * prod(Fraction(p, q)**k for p, q, k in rows)
            low, high = product_bounds(iter(rows), s)
            self.assertLessEqual(low, exact)
            self.assertLessEqual(exact, high)


if __name__ == "__main__":
    unittest.main()
