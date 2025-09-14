import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        self.assertEqual(self.calculator.add(12.34, 56.78), 69.12)
        self.assertEqual(self.calculator.getResult(), 69.12)

    def test_add_negative_and_positive_floats(self):
        self.assertEqual(self.calculator.add(-10.5, 25.2), 14.7)
        self.assertEqual(self.calculator.getResult(), 14.7)

    def test_subtract_positive_floats(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_from_positive(self):
        self.assertEqual(self.calculator.subtract(7.8, -2.1), 9.9)
        self.assertEqual(self.calculator.getResult(), 9.9)

    def test_multiply_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        self.assertEqual(self.calculator.multiply(2.5, -4.0), -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_floats(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_by_positive(self):
        self.assertEqual(self.calculator.divide(-10.0, 2.0), -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held, sys.stdout = sys.stdout, StringIO()

    def tearDown(self):
        sys.stdout = self.held

    @patch('builtins.input', side_effect=['1', '10', '5', '2', '5', '2', '10', '0', '5', '6'])
    def test_start_menu_add_divide_by_zero_clear_exit(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("10.0 + 5.0 = 15.0", output)
        self.assertIn("Cannot divide by zero", output)
        self.assertIn("Calculator cleared. Result: 0.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    def test_start_menu_clear_exit(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Calculator cleared. Result: 0.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['1', 'a', '5', '6'])
    def test_start_menu_invalid_input(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid input. Please enter a number.", output)
        self.assertIn("Goodbye!", output)
    
    @patch('builtins.input', side_effect=['7', '6'])
    def test_start_menu_invalid_choice(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid choice. Please try again.", output)
        self.assertIn("Goodbye!", output)

    def test_get_number_input_valid(self):
        with patch('builtins.input', return_value='123.45'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 123.45)

    def test_get_number_input_invalid_then_valid(self):
        with patch('builtins.input', side_effect=['abc', '67.89']):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 67.89)
    
    @patch('builtins.input', side_effect=['1','2.5','4.0','2','10.5','5.2','3','2.5','-4.0','4','10.0','2.0','5','6'])
    def test_full_calculator_session(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("2.5 + 4.0 = 6.5", output)
        self.assertIn("10.5 - 5.2 = 5.3", output)
        self.assertIn("2.5 * -4.0 = -10.0", output)
        self.assertIn("10.0 / 2.0 = 5.0", output)
        self.assertIn("Calculator cleared. Result: 0.0", output)
        self.assertIn("Goodbye!", output)

if __name__ == '__main__':
    unittest.main()