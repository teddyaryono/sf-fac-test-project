import unittest

from ft_p11 import greet


class GreetTest(unittest.TestCase):
    def test_greet(self) -> None:
        self.assertEqual(greet("Ann"), "Hello, Ann")


if __name__ == "__main__":
    unittest.main()
