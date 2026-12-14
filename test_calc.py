import unittest

from calc import add, negate, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    # Checks negate flips the sign of positive, negative and zero values.
    def test_negate(self) -> None:
        self.assertEqual(negate(5), -5)
        self.assertEqual(negate(-3), 3)
        self.assertEqual(negate(0), 0)


if __name__ == "__main__":
    unittest.main()
