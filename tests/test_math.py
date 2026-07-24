"""Tests for math utilities."""
from mathutils.fibonacci import fibonacci
from mathutils.primes import is_prime
from mathutils.gcd import gcd, lcm

def test_fibonacci():
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(5) == [0, 1, 1, 2, 3]

def test_is_prime():
    assert not is_prime(0)
    assert not is_prime(1)
    assert is_prime(2)
    assert is_prime(17)
    assert not is_prime(18)

def test_gcd_lcm():
    assert gcd(12, 8) == 4
    assert lcm(4, 6) == 12
