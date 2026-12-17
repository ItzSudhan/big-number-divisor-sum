import os
from math import gcd, isqrt


def is_prime(n):  # Miller-Rabin, exact below 3.3e24 with these bases
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):  # Pollard-Brent, a gcd every 64 steps, new constant on failure
    for c in range(1, n):
        y, r, g = 2, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                q = 1
                for _ in range(64):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 64
            r *= 2
        if g < n:
            return g


def split(n, ps):  # n has no prime factor below 1000
    if n < 10**6 or is_prime(n):
        ps.append(n)
    elif isqrt(n) ** 2 == n:
        split(isqrt(n), ps)
        split(isqrt(n), ps)
    else:
        d = rho(n)
        split(d, ps)
        split(n // d, ps)


def sigma(n):
    ps = []
    for p in range(2, 1000):
        while n % p == 0:
            ps.append(p)
            n //= p
    if n > 1:
        split(n, ps)
    s = 1
    for p in set(ps):
        s *= (p ** (ps.count(p) + 1) - 1) // (p - 1)
    return s


i = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
o = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
for f in os.listdir(i):
    xs = open(os.path.join(i, f)).read().split()[1:]
    with open(os.path.join(o, f[:-3] + ".out"), "w") as w:
        w.write("".join("%d\n" % sigma(int(x)) for x in xs))
