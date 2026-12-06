"""A small calculator library built on the Python standard library only."""


def add(a, b):
    """Return the sum of ``a`` and ``b``."""
    return a + b


def subtract(a, b):
    """Return ``a`` minus ``b``."""
    return a - b


def multiply(a, b):
    """Return the product of ``a`` and ``b``."""
    return a * b


def divide(a, b):
    """Return ``a`` divided by ``b`` using true division.

    The result is always a float, even for two integers (``divide(7, 2)``
    is ``3.5``). Raises ``ZeroDivisionError`` when ``b`` is zero.
    """
    return a / b


def power(base, exponent):
    """Return ``base`` raised to ``exponent`` (``base ** exponent``)."""
    return base ** exponent


def modulo(a, b):
    """Return the remainder of ``a`` divided by ``b`` (``a % b``)."""
    return a % b
