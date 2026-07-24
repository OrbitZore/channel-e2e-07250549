"""Factorial utilities."""

def factorial(n: int) -> int:
    """Compute n! iteratively."""
    if n < 0:
        raise ValueError("factorial not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
