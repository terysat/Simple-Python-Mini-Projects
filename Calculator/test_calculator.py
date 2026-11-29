import unittest
from calculator_logic import calculate

# Unit tests for the calculator's mathematical operations
class TestCalculator(unittest.TestCase):

    # Test addition
    def test_addition(self):
        self.assertEqual(calculate("5+3"), "8")

    # Test subtraction
    def test_subtraction(self):
        self.assertEqual(calculate("10-4"), "6")

    # Test multiplication
    def test_multiplication(self):
        self.assertEqual(calculate("6*3"), "18")

    # Test division
    def test_division(self):
        self.assertEqual(calculate("12/4"), "3.0")

    # Test division by zero
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("5/0")


if __name__ == "__main__":
    unittest.main()
