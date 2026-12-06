import unittest

import calculator


class AddTests(unittest.TestCase):
    def test_adds_two_integers(self):
        self.assertEqual(calculator.add(2, 3), 5)

    def test_adds_floats(self):
        self.assertAlmostEqual(calculator.add(0.1, 0.2), 0.3)

    def test_adds_integer_and_float(self):
        self.assertEqual(calculator.add(2, 0.5), 2.5)

    def test_adds_negative_values(self):
        self.assertEqual(calculator.add(-4, -6), -10)
        self.assertEqual(calculator.add(-4, 6), 2)

    def test_adding_zero_returns_other_operand(self):
        self.assertEqual(calculator.add(7, 0), 7)

    def test_adds_large_integers_exactly(self):
        self.assertEqual(
            calculator.add(10**20, 1), 100_000_000_000_000_000_001
        )


class SubtractTests(unittest.TestCase):
    def test_subtracts_two_integers(self):
        self.assertEqual(calculator.subtract(10, 4), 6)

    def test_result_can_be_negative(self):
        self.assertEqual(calculator.subtract(4, 10), -6)

    def test_subtracts_floats(self):
        self.assertAlmostEqual(calculator.subtract(5.5, 2.25), 3.25)

    def test_subtracts_negative_values(self):
        self.assertEqual(calculator.subtract(-3, -8), 5)

    def test_subtracting_a_value_from_itself_is_zero(self):
        self.assertEqual(calculator.subtract(9.75, 9.75), 0)


class MultiplyTests(unittest.TestCase):
    def test_multiplies_two_integers(self):
        self.assertEqual(calculator.multiply(6, 7), 42)

    def test_multiplies_floats(self):
        self.assertAlmostEqual(calculator.multiply(1.5, 2.5), 3.75)

    def test_negative_times_positive_is_negative(self):
        self.assertEqual(calculator.multiply(-3, 4), -12)

    def test_negative_times_negative_is_positive(self):
        self.assertEqual(calculator.multiply(-3, -4), 12)

    def test_multiplying_by_zero_is_zero(self):
        self.assertEqual(calculator.multiply(123.4, 0), 0)


class DivideTests(unittest.TestCase):
    def test_divides_two_integers(self):
        self.assertEqual(calculator.divide(12, 4), 3)

    def test_whole_number_result_is_a_float(self):
        cases = [
            ((12, 4), 3.0),
            ((-9, 3), -3.0),
            ((0, 5), 0.0),
        ]
        for (a, b), expected in cases:
            with self.subTest(a=a, b=b):
                result = calculator.divide(a, b)
                self.assertIsInstance(result, float)
                self.assertEqual(result, expected)

    def test_integer_division_is_true_division(self):
        self.assertEqual(calculator.divide(7, 2), 3.5)

    def test_divides_floats(self):
        self.assertAlmostEqual(calculator.divide(7.5, 2.5), 3.0)

    def test_divides_negative_values(self):
        self.assertEqual(calculator.divide(-9, 3), -3)
        self.assertEqual(calculator.divide(9, -3), -3)
        self.assertEqual(calculator.divide(-9, -3), 3)

    def test_zero_divided_by_number_is_zero(self):
        self.assertEqual(calculator.divide(0, 5), 0)

    def test_dividing_by_integer_zero_raises_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(1, 0)

    def test_dividing_by_float_zero_raises_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(1.5, 0.0)

    def test_dividing_by_negative_zero_raises_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(-2, -0.0)

    def test_dividing_zero_by_zero_raises_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(0, 0)


class PowerTests(unittest.TestCase):
    def test_raises_to_positive_integer_exponent(self):
        self.assertEqual(calculator.power(2, 3), 8)
        self.assertEqual(calculator.power(5, 1), 5)
        self.assertEqual(calculator.power(10, 20), 100_000_000_000_000_000_000)

    def test_integer_base_and_positive_exponent_returns_an_int(self):
        result = calculator.power(2, 3)
        self.assertIs(type(result), int)
        self.assertEqual(result, 8)

    def test_integer_base_and_negative_exponent_returns_a_float(self):
        result = calculator.power(2, -3)
        self.assertIs(type(result), float)
        self.assertEqual(result, 0.125)

    def test_zero_exponent_returns_one(self):
        self.assertEqual(calculator.power(7, 0), 1)
        self.assertEqual(calculator.power(-3, 0), 1)
        self.assertEqual(calculator.power(2.5, 0), 1)
        self.assertEqual(calculator.power(0, 0), 1)

    def test_negative_exponent_returns_reciprocal(self):
        self.assertEqual(calculator.power(2, -1), 0.5)
        self.assertEqual(calculator.power(2, -3), 0.125)
        self.assertEqual(calculator.power(-2, -2), 0.25)

    def test_negative_base(self):
        self.assertEqual(calculator.power(-2, 2), 4)
        self.assertEqual(calculator.power(-2, 3), -8)
        self.assertEqual(calculator.power(-1.5, 2), 2.25)

    def test_fractional_exponent_with_positive_base(self):
        self.assertEqual(calculator.power(9, 0.5), 3.0)
        self.assertAlmostEqual(calculator.power(8, 1 / 3), 2.0)
        self.assertAlmostEqual(calculator.power(2, 1.5), 2.8284271247461903)

    def test_zero_to_negative_exponent_raises_zero_division_error(self):
        cases = [(0, -1), (0, -2.5), (0.0, -1), (-0.0, -3)]
        for base, exponent in cases:
            with self.subTest(base=base, exponent=exponent):
                with self.assertRaises(ZeroDivisionError):
                    calculator.power(base, exponent)


class ModuloTests(unittest.TestCase):
    def test_remainder_of_positive_integers(self):
        self.assertEqual(calculator.modulo(7, 3), 1)
        self.assertEqual(calculator.modulo(9, 3), 0)
        self.assertEqual(calculator.modulo(2, 5), 2)

    def test_result_takes_the_sign_of_the_divisor(self):
        cases = [
            ((-7, 3), 2),
            ((7, -3), -2),
            ((-7, -3), -1),
            ((-9, 3), 0),
            ((0, -4), 0),
        ]
        for (a, b), expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(calculator.modulo(a, b), expected)

    def test_floating_point_operands(self):
        cases = [
            ((7.5, 2), 1.5),
            ((5.5, 2.5), 0.5),
            ((7, 2.5), 2.0),
            ((-7.5, 2), 0.5),
            ((7.5, -2), -0.5),
            ((-7.5, -2), -1.5),
        ]
        for (a, b), expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(calculator.modulo(a, b), expected)

    def test_zero_divisor_raises_zero_division_error(self):
        cases = [(1, 0), (0, 0), (-5, 0), (1.5, 0.0), (-2, -0.0)]
        for a, b in cases:
            with self.subTest(a=a, b=b):
                with self.assertRaises(ZeroDivisionError):
                    calculator.modulo(a, b)


if __name__ == "__main__":
    unittest.main()
