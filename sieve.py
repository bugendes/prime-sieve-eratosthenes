#!/usr/bin/env python3
"""Sieve of Eratosthenes with wheel factorization."""
import math, time

def sieve_basic(n):
    is_prime = [False, False] + [True] * (n - 1)
    for i in range(2, int(math.isqrt(n)) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    return [i for i in range(n+1) if is_prime[i]]

def sieve_wheel(n):
    """Skip multiples of 2, 3, 5 for speed."""
    if n < 2: return []
    sieve = bytearray(n+1)
    for i in range(2, min(n+1, 4)): sieve[i] = 1
    for i in range(5, n+1, 2):
        if i % 3 != 0 and i % 5 != 0:
            sieve[i] = 1
    sieve[2] = sieve[3] = sieve[5] = 1
    for i in range(7, int(math.isqrt(n)) + 1, 2):
        if sieve[i]:
            for j in range(i*i, n+1, i*2):
                sieve[j] = 0
    return [i for i in range(2, n+1) if sieve[i]]

def goldbach(n):
    if n % 2 != 0 or n < 4: return None
    primes = set(sieve_wheel(n))
    for p in primes:
        if (n - p) in primes: return (p, n - p)

if __name__ == "__main__":
    N = 1_000_000
    t0 = time.time()
    primes = sieve_wheel(N)
    print(f"Primes up to {N:,}: {len(primes):,} ({time.time()-t0:.3f}s)")
    print(f"First 15: {primes[:15]}")
    print(f"\nGoldbach (even 4-20):")
    for n in range(4, 21, 2):
        print(f"  {n} = {goldbach(n)}")\n