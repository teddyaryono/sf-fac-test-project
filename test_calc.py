import unittest

from calc import add, minimum, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_minimum(self) -> None:
        self.assertEqual(minimum(1, 2), 1)
        self.assertEqual(minimum(2, 1), 1)
        self.assertEqual(minimum(4, 4), 4)
        self.assertEqual(minimum(-3, -1), -3)
        self.assertEqual(minimum(-1, -3), -3)
        self.assertEqual(minimum(-2, 5), -2)


if __name__ == "__main__":
    unittest.main()
