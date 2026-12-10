import unittest

from calc import add, modulo, subtract


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_modulo(self) -> None:
        self.assertEqual(modulo(7, 3), 1)
        self.assertEqual(modulo(6, 3), 0)

    def test_modulo_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            modulo(1, 0)


if __name__ == "__main__":
    unittest.main()
