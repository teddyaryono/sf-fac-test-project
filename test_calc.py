import unittest

from calc import add, multiply, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(4, 3), 12)
        self.assertEqual(multiply(4, 0), 0)
        self.assertEqual(multiply(-4, 3), -12)

    def test_multiply_negatives_and_identity(self) -> None:
        self.assertEqual(multiply(-4, -3), 12)
        self.assertEqual(multiply(7, 1), 7)
        self.assertEqual(multiply(3, 4), multiply(4, 3))


if __name__ == "__main__":
    unittest.main()
