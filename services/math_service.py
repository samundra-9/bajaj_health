from math import gcd
from functools import reduce


def fibonacci(n):
    if n < 0:
        raise ValueError("Number must be non-negative")
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def get_primes(arr):
    return [x for x in arr if is_prime(x)]


def lcm(a, b):
    return abs(a * b) // gcd(a, b)


def get_lcm(arr):
    return reduce(lcm, arr)


def get_hcf(arr):
    return reduce(gcd, arr)
