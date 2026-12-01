
"""Simple calculator module for CI/CD lab."""


def add(a, b):
    """Return sum of a and b."""
    return a + b


def subtract(a, b):
    """Return difference of a and b."""
    return a - b


def multiply(a, b):
    """Return product of a and b."""
    return a * b


def divide(a, b):
    """Return quotient of a and b."""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


def power(a, b):
    """Return a raised to power b."""
    return a ** b
