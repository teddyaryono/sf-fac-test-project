import unittest

from calc import add, is_even, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_is_even(self) -> None:
        for n in (4, 0, -2):
            self.assertTrue(is_even(n))
        for n in (3, -1):
            self.assertFalse(is_even(n))


if __name__ == "__main__":
    unittest.main()
