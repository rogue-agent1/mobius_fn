#!/usr/bin/env python3
"""Möbius function, Euler totient, and multiplicative functions — zero deps."""

def sieve_smallest_factor(n):
    spf = list(range(n+1))
    for i in range(2, int(n**0.5)+1):
        if spf[i] == i:
            for j in range(i*i, n+1, i):
                if spf[j] == j: spf[j] = i
    return spf

def factorize(n, spf):
    factors = {}
    while n > 1:
        p = spf[n]; e = 0
        while n % p == 0: n //= p; e += 1
        factors[p] = e
    return factors

def mobius(n, spf):
    f = factorize(n, spf)
    if any(e > 1 for e in f.values()): return 0
    return 1 if len(f) % 2 == 0 else -1

def euler_totient(n, spf):
    f = factorize(n, spf)
    result = n
    for p in f: result = result // p * (p-1)
    return result

def mobius_sieve(n):
    mu = [0]*(n+1); mu[1] = 1
    primes = []; is_prime = [True]*(n+1)
    for i in range(2, n+1):
        if is_prime[i]: primes.append(i); mu[i] = -1
        for p in primes:
            if i*p > n: break
            is_prime[i*p] = False
            if i % p == 0: mu[i*p] = 0; break
            mu[i*p] = -mu[i]
    return mu

def test():
    spf = sieve_smallest_factor(100)
    assert mobius(1, spf) == 1
    assert mobius(6, spf) == 1  # 2*3, even # of factors
    assert mobius(30, spf) == -1  # 2*3*5
    assert mobius(4, spf) == 0  # 2^2
    assert euler_totient(12, spf) == 4  # {1,5,7,11}
    assert euler_totient(1, spf) == 1
    mu = mobius_sieve(20)
    assert mu[1]==1 and mu[2]==-1 and mu[6]==1 and mu[4]==0
    print(f"μ(30)={mobius(30,spf)}, φ(12)={euler_totient(12,spf)}")
    print("All tests passed!")

if __name__ == "__main__": test()
