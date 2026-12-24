import unittest

from calc import add, quadruple, quintuple, square, subtract, tredecuple, triple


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

    def test_tredecuple(self) -> None:
        self.assertEqual(tredecuple(2), 26)
        self.assertEqual(tredecuple(-1), -13)
        self.assertEqual(tredecuple(0), 0)


if __name__ == "__main__":
    unittest.main()
