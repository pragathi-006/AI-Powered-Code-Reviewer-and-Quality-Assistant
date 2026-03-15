"""
This module provides documented functions for basic mathematical operations.
"""

def add(a, b):
    """Add two numbers.
:param a: first number
:type a: int or float
:param b: second number
:type b: int or float
:return: sum of a and b
:rtype: int or float"""
    return a + b

def subtract(a, b):
    """Subtract two numbers.
:param a: The minuend.
:type a: int or float
:param b: The subtrahend.
:type b: int or float
:return: The difference between *a* and *b*.
:rtype: int or float"""
    return a - b

def multiply(a, b):
    """multiply function."""
    return a * b

def divide(a, b):
    """Divides a by b, returning ``None`` if ``b`` is zero.
:param a: dividend
:type a: numbers.Number
:param b: divisor
:type b: numbers.Number
:return: result of the division or ``None`` when ``b`` is zero
:rtype: float or None"""
    if b == 0:
        return None
    return a / b

def square(x):
    """Return the square of x.
:param x: number to be squared
:type x: int or float
:return: square of x
:rtype: int or float"""
    return x * x

def cube(x):
    """Compute the cube of a number.
:param x: The number to be cubed.
:type x: int or float
:return: The cube of the input number.
:rtype: int or float"""
    return x * x * x