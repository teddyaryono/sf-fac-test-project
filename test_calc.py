import unittest

from calc import add, maximum, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_maximum(self) -> None:
        self.assertEqual(maximum(5, 3), 5)
        self.assertEqual(maximum(3, 5), 5)
        self.assertEqual(maximum(4, 4), 4)
        self.assertEqual(maximum(-2, -7), -2)
        self.assertEqual(maximum(-7, -2), -2)
        self.assertEqual(maximum(-1, 1), 1)


if __name__ == "__main__":
    unittest.main()
