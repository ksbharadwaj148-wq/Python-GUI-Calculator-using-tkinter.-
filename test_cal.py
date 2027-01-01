
"""Unit test for the cal.py"""


import unittest
import math

from cal import add, div, mod, mult, pow, sqroot, sub


class TestCal(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2,3),5)
        self.assertAlmostEqual(add(0.4,0.4),0.8)

    def test_sub(self) -> None:
        self.assertEqual(sub(111,50),61)
        self.assertAlmostEqual(sub(18,20),-2)

    def test_mult(self) -> None:
        self.assertEqual(mult(2,3),6)
        self.assertAlmostEqual(mult(-4,-5),20)

    def test_div(self) -> None:
        self.assertEqual(div(1,5),0.2)
        #self.assertAlmostEqual(div(20,3),20/3)
        #self.assertAlmostEqual(div(20,3),0.6666, places=4)
        with self.assertRaises(ZeroDivisionError):
            div(10,0)

    def test_pow(self) -> None:
        self.assertEqual(pow(2,5),32)
        self.assertEqual(pow(4,0),1)

    def test_mod(self) -> None:
        self.assertEqual(mod(100,3),1)
        with self.assertRaises(ZeroDivisionError):
            mod(4,0)

    def test_sqroot(self) -> None:
        self.assertAlmostEqual(sqroot(16), 4.0)
        self.assertEqual(sqroot(0),0.0)
        with self.assertRaises(ValueError):
            sqroot(-10)


if __name__ == "__main__":
    unittest.main()