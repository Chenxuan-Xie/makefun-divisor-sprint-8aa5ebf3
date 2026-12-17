import os
from math import gcd, isqrt

# Deterministic Miller-Rabin bases for every n < 2**64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
         53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def is_prime(n):
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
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


def rho(n, gcd=gcd):
    """One nontrivial factor of composite n, by Brent's Pollard rho."""
    # Vary the polynomial with n, so no single x*x+1 failure case in a
    # test set can stall every number; retry with the next constant if
    # a cycle nevertheless collapses onto n itself.
    c = ((n >> 29) ^ n) % 99991 + 1
    y = (n >> 17) % 100003 + 2
    while True:
        g = 1
        r = 1
        q = 1
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                # Four steps at a time, reducing the difference
                # product modulo n only on the fourth: the product
                # stays under about 2**250, and three modular
                # reductions in four are saved.
                for _ in range(lim >> 2):
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q *= x - y
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                for _ in range(lim & 3):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1
        y += 1


def sigma(x):
    factors = {}
    n = x
    for p in SMALL:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
            if n == 1:
                break
    if n > 1:
        # Stack of (value, multiplicity): a perfect square is factored
        # once at double multiplicity, which also disposes of squares
        # of large primes without any rho work.
        stack = [(n, 1)]
        while stack:
            v, mult = stack.pop()
            if v == 1:
                continue
            if is_prime(v):
                factors[v] = factors.get(v, 0) + mult
                continue
            r = isqrt(v)
            if r * r == v:
                stack.append((r, mult * 2))
                continue
            d = rho(v)
            stack.append((d, mult))
            stack.append((v // d, mult))
    result = 1
    for p, e in factors.items():
        term = 1
        power = 1
        for _ in range(e):
            power *= p
            term += power
        result *= term
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    cache = {}
    out = []
    append = out.append
    for x in nums[1:1 + nums[0]]:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        append(str(v))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


main()
