"""GCD and LCM utilities."""

def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor."""
    while b:
        a, b = b, a % b
    return a

def lcm(a: int, b: int) -> int:
    """Compute the least common multiple."""
    return abs(a * b) // gcd(a, b)
