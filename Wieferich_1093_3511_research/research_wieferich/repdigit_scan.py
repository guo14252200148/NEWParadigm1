#!/usr/bin/env python3
"""Finite scan of short-repdigit candidate orders for base-2 Wieferich primes.

Search space: 2<=b<=32, 2<=ell<=8, 1<=c<b, 1<=r<=12,
    d=c*(b^ell-1)/(b-1), p=r*d+1.
For every candidate p<2^64, SymPy's deterministic fixed-width primality test is
used; every reported hit is then checked by exact modular exponentiation.
"""
import json
from pathlib import Path
from sympy import isprime, n_order

seen = set()
hits = []
prime_candidates = 0
tested = 0
max_p = 0
for b in range(2, 33):
    R = 1
    for ell in range(2, 9):
        R = (b ** ell - 1) // (b - 1)
        for c in range(1, b):
            d = c * R
            for r in range(1, 13):
                if (d, r) in seen:
                    continue
                seen.add((d, r))
                p = r * d + 1
                max_p = max(max_p, p)
                tested += 1
                if p >= 2 ** 64 or not isprime(p):
                    continue
                prime_candidates += 1
                residue = pow(2, d, p * p)
                if residue == 1:
                    # p=rd+1 makes the full Fermat quotient condition immediate.
                    assert pow(2, p - 1, p * p) == 1
                    order = n_order(2, p)
                    assert d % order == 0
                    hits.append({"b": b, "ell": ell, "c": c, "r": r,
                                 "d": d, "p": p, "actual_order": order})

out = {
    "space": {"base_min": 2, "base_max": 32, "length_min": 2,
              "length_max": 8, "digit_c": "1<=c<b", "r_min": 1, "r_max": 12},
    "unique_candidates": tested,
    "prime_candidates": prime_candidates,
    "max_candidate_p": max_p,
    "hits": hits,
    "interpretation": "Finite search only; no assertion beyond the listed parameter box."
}
Path(__file__).with_name("repdigit_scan_results.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
