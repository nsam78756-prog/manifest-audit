import unittest
from fractions import Fraction
from math import comb

from manifest_audit.audit import mcnemar


class ExactMcNemar(unittest.TestCase):
    def test_reference_large_counts(self):
        for a, b in [(600,650), (1000,1000), (510,514), (0,1024), (700,701)]:
            with self.subTest(a=a,b=b):
                n = a+b
                p = Fraction(2*sum(comb(n,i) for i in range(min(a,b)+1)), 2**n)
                expected = float(min(1,p))
                self.assertEqual(mcnemar(a,b),expected)
                self.assertEqual(mcnemar(b,a),expected)

    def test_near_even_14042(self):
        # At one below the centre the two tails omit only the central mass.
        n = 14042
        exact = 1 - Fraction(comb(n,n//2),2**n)
        self.assertEqual(mcnemar(7020,7022),float(exact))
