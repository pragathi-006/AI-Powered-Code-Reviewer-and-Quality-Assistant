"""This module provides documented functions."""

def generator_example(n):
    """Generate numbers from 0 to n‑1.
Parameters
----------
n : int
Upper bound (exclusive) of the sequence.
Yields
------
int
The next integer in the sequence."""
    for i in range(n):
        yield i

def raises_example(x):
    """Multiply the input by two, raising an error for negative values.
Parameters
----------
x : int or float
Input number to be doubled. Must be non-negative.
Returns
-------
int or float
The result of multiplying ``x`` by two.
Raises
------
ValueError
If ``x`` is negative."""
    if x < 0:
        raise ValueError('Input number is negative')
    return x * 2