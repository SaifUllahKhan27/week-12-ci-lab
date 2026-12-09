import unittest

from calculator import add, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(7, 5), 12)
        self.assertEqual(add(-7, 5), -2)

    def test_subtract(self):
        self.assertEqual(subtract(9, 4), 5)
        self.assertEqual(subtract(4, 9), -5)

    def test_multiply(self):
        self.assertEqual(multiply(6, 4), 24)
        self.assertEqual(multiply(-6, 4), -24)
        self.assertEqual(multiply(6, 0), 0)


if __name__ == "__main__":
    unittest.main()
