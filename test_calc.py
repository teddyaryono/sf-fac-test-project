import unittest

from calc import add, quadruple, quintuple, sextuple, square, subtract, triple


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(5, 3), 2)

    def test_square(self) -> None:
        self.assertEqual(square(4), 16)
        self.assertEqual(square(-3), 9)
        self.assertEqual(square(0), 0)

    def test_triple(self) -> None:
        self.assertEqual(triple(4), 12)
        self.assertEqual(triple(-3), -9)
        self.assertEqual(triple(0), 0)

    def test_quadruple(self) -> None:
        self.assertEqual(quadruple(4), 16)
        self.assertEqual(quadruple(-3), -12)
        self.assertEqual(quadruple(0), 0)

    def test_quintuple(self) -> None:
        self.assertEqual(quintuple(4), 20)
        self.assertEqual(quintuple(-3), -15)
        self.assertEqual(quintuple(0), 0)

    def test_sextuple(self) -> None:
        self.assertEqual(sextuple(4), 24)
        self.assertEqual(sextuple(-3), -18)
        self.assertEqual(sextuple(0), 0)


if __name__ == "__main__":
    unittest.main()
