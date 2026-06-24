"""Basic arithmetic and mathematical operations."""

import math
from typing import List, Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    return a + b


def subtract(a: Number, b: Number) -> Number:
    return a - b


def multiply(a: Number, b: Number) -> Number:
    return a * b


def divide(a: Number, b: Number) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(base: Number, exponent: Number) -> Number:
    return base ** exponent


def sqrt(n: Number) -> float:
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number")
    return math.sqrt(n)


def factorial(n: int) -> int:
    if not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is only defined for non-negative integers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def mean(numbers: List[Number]) -> float:
    if not numbers:
        raise ValueError("Cannot compute mean of an empty list")
    for i, v in enumerate(numbers):
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            raise TypeError(f"Expected numeric value at index {i}, got {type(v).__name__}")
    return sum(numbers) / len(numbers)


def median(numbers: List[Number]) -> float:
    if not numbers:
        raise ValueError("Cannot compute median of an empty list")
    for i, v in enumerate(numbers):
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            raise TypeError(f"Expected numeric value at index {i}, got {type(v).__name__}")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return float(sorted_nums[mid])


def gcd(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("GCD is only defined for integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("LCM is only defined for integers")
    if a == 0 and b == 0:
        return 0
    return abs(a * b) // gcd(a, b)
