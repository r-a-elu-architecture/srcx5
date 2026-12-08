#!/usr/bin/env python3
"""Verify-cost head-to-head (semiprime factoring) — SELF-CONTAINED public reproducer.
Cost to CHECK a result vs cost to RECOMPUTE it. Standard-library Python only; no model, no API, no
private code. The number-theory primitives below are the generic, public ones (Pollard-Brent rho,
deterministic Miller-Rabin) — not the RSOS core. See PREREG_VERIFYCOST.md.

  python3 verifycost_public.py [N]   ->  writes RESULTS_VERIFYCOST.json, prints median/min ratio

Cost unit = modular multiplications (W.n), counted identically to the sealed run, so results reproduce
byte-for-byte on any machine.
"""
import hashlib, json, math, os, random, statistics, sys, time

class Work:
    n = 0
W = Work()

def mulmod(a, b, m): W.n += 1; return a * b % m
def powmod(a, e, m):
    r = 1; a %= m
    while e:
        if e & 1: r = mulmod(r, a, m)
        a = mulmod(a, a, m); e >>= 1
    return r

BASES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]
def is_prime(n):
    if n < 2: return False
    for p in BASES:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in BASES:
        x = powmod(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = mulmod(x, x, n)
            if x == n - 1: break
        else: return False
    return True

def rho(n, seed, deadline):
    if n % 2 == 0: return 2
    rng = random.Random(seed)
    while True:
        y, c, m = rng.randrange(1, n), rng.randrange(1, n), 128; g = r = q = 1
        while g == 1:
            if time.time() > deadline: return None
            x = y
            for _ in range(r): y = (mulmod(y, y, n) + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (mulmod(y, y, n) + c) % n; q = mulmod(q, abs(x - y), n)
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1: ys = (mulmod(ys, ys, n) + c) % n; g = math.gcd(abs(x - ys), n)
        if g != n: return g

def factor(n, seed, deadline):
    out, stack = [], [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        for p in BASES:
            while m % p == 0: out.append(p); m //= p
        if m == 1: continue
        if is_prime(m): out.append(m); continue
        if time.time() > deadline: return None
        d = rho(m, seed, deadline)
        if d is None: return None
        stack += [d, m // d]
    return sorted(out)

# ---- benchmark (identical protocol to the sealed run) ----
def prime_bits(rng, b):
    while True:
        x = rng.getrandbits(b) | (1 << (b - 1)) | 1
        w = W.n; ok = is_prime(x); W.n = w
        if ok: return x

def make_instances(n):
    out = []
    for i in range(n):
        rng = random.Random(f"verifycost:{i}")
        p = prime_bits(rng, 32); q = prime_bits(rng, 32)
        out.append({"i": i, "n": p * q})
    return out

def find_cost(n):
    W.n = 0; fs = factor(n, seed=n, deadline=time.time() + 30); return fs, W.n

def check_cost(n, fs):
    W.n = 0; prod = 1
    for f in fs: prod *= f
    ok = (prod == n) and all(is_prime(f) for f in fs)
    return ok, W.n

def sha256_file(path): return hashlib.sha256(open(path, "rb").read()).hexdigest()

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    insts = make_instances(N); rows, ratios = [], []; all_ok = True
    for inst in insts:
        n = inst["n"]; fs, fc = find_cost(n)
        if fs is None:
            all_ok = False; rows.append({"i": inst["i"], "n": n, "error": "find timed out"}); continue
        ok, cc = check_cost(n, fs); all_ok = all_ok and ok
        ratio = (fc / cc) if cc else None
        if ratio is not None: ratios.append(ratio)
        rows.append({"i": inst["i"], "n": n, "factors": fs, "find_cost": fc, "check_cost": cc,
                     "ratio_find_over_check": ratio, "certificate_ok": ok})
    med = statistics.median(ratios) if ratios else None
    mn = min(ratios) if ratios else None
    pre = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREREG_VERIFYCOST.md")
    result = {"benchmark": "verifycost.factoring.v1",
              "prereg_sha256": sha256_file(pre) if os.path.exists(pre) else None,
              "n_instances": N, "all_certificates_ok": all_ok,
              "median_find_over_check": med, "min_find_over_check": mn,
              "pass": bool(all_ok and med is not None and med >= 50), "rows": rows}
    outp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "RESULTS_VERIFYCOST.json")
    with open(outp, "w") as f: json.dump(result, f, sort_keys=True, indent=1)
    print(f"instances={N}  all_certificates_ok={all_ok}")
    print(f"median FIND/CHECK = {med:.1f}x   min = {mn:.1f}x")
    print(f"PASS = {result['pass']}   results sha256 {sha256_file(outp)[:16]}…")

if __name__ == "__main__":
    main()
