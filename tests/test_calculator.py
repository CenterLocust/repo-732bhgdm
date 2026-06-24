"""Tests for src/calculator.py."""

import math

import pytest

from src.calculator import (
    add,
    divide,
    factorial,
    gcd,
    lcm,
    mean,
    median,
    multiply,
    power,
    sqrt,
    subtract,
)


class TestAdd:
    def test_positive_integers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_mixed_sign(self):
        assert add(-1, 5) == 4

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_zero(self):
        assert add(0, 0) == 0


class TestSubtract:
    def test_basic(self):
        assert subtract(10, 3) == 7

    def test_negative_result(self):
        assert subtract(3, 10) == -7

    def test_floats(self):
        assert subtract(5.5, 2.2) == pytest.approx(3.3)


class TestMultiply:
    def test_basic(self):
        assert multiply(3, 4) == 12

    def test_zero(self):
        assert multiply(5, 0) == 0

    def test_negative(self):
        assert multiply(-3, 4) == -12

    def test_floats(self):
        assert multiply(2.5, 4) == 10.0


class TestDivide:
    def test_basic(self):
        assert divide(10, 2) == 5.0

    def test_float_result(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            divide(5, 0)

    def test_negative_divisor(self):
        assert divide(10, -2) == -5.0


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_float_base(self):
        assert power(2.0, 3) == 8.0


class TestSqrt:
    def test_perfect_square(self):
        assert sqrt(9) == 3.0

    def test_non_perfect_square(self):
        assert sqrt(2) == pytest.approx(math.sqrt(2))

    def test_zero(self):
        assert sqrt(0) == 0.0

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            sqrt(-4)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_one(self):
        assert factorial(1) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_float_raises(self):
        with pytest.raises(ValueError):
            factorial(3.5)  # type: ignore[arg-type]


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 2]) == 2.0

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])

    def test_already_sorted(self):
        assert median([1, 2, 3, 4, 5]) == 3.0


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(0, 5) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4

    def test_non_integer_raises(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)  # type: ignore[arg-type]


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same(self):
        assert lcm(5, 5) == 5

    def test_zero(self):
        assert lcm(0, 0) == 0

    def test_non_integer_raises(self):
        with pytest.raises(TypeError):
            lcm(3.5, 2)  # type: ignore[arg-type]
