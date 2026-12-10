import unittest

from calc import add, power, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_power(self) -> None:
        self.assertEqual(power(2, 3), 8)
        self.assertEqual(power(5, 0), 1)

    def test_power_negative_base_and_identity(self) -> None:
        self.assertEqual(power(-2, 3), -8)
        self.assertEqual(power(-2, 2), 4)
        self.assertEqual(power(7, 1), 7)
        self.assertEqual(power(0, 5), 0)


if __name__ == "__main__":
    unittest.main()
