"""Kiểm thử đơn vị (Unit Tests) cho module app.calculator."""

import unittest

from app.calculator import (
    add,
    calculate,
    divide,
    format_equation,
    format_number,
    multiply,
    subtract,
)


class TestCalculator(unittest.TestCase):
    """Nhóm các ca kiểm thử cho 4 phép tính và xử lý lỗi."""

    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-4, 4), 0)
        self.assertAlmostEqual(add(1.5, 2.25), 3.75)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(3, 7), -4)
        self.assertAlmostEqual(subtract(5.5, 2.1), 3.4)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(3, 5), 15)
        self.assertEqual(multiply(-2, 6), -12)
        self.assertEqual(multiply(7, 0), 0)

    def test_divide(self) -> None:
        self.assertEqual(divide(8, 2), 4)
        self.assertAlmostEqual(divide(7, 2), 3.5)
        self.assertEqual(divide(-9, 3), -3)

    def test_divide_by_zero(self) -> None:
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_calculate_valid_operators(self) -> None:
        self.assertEqual(calculate("+", 4, 5), 9)
        self.assertEqual(calculate("-", 9, 3), 6)
        self.assertEqual(calculate("*", 2, 7), 14)
        self.assertEqual(calculate("/", 12, 4), 3)

    def test_calculate_invalid_operator(self) -> None:
        with self.assertRaises(ValueError):
            calculate("%", 5, 2)

    def test_format_number(self) -> None:
        self.assertEqual(format_number(8.0), "8")
        self.assertEqual(format_number(3.5), "3.5")

    def test_format_equation(self) -> None:
        self.assertEqual(format_equation("+", 10.0, 5.0, 15.0), "10 + 5 = 15")
        self.assertEqual(format_equation("/", 7.0, 2.0, 3.5), "7 / 2 = 3.5")


if __name__ == "__main__":
    unittest.main()
