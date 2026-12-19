#!/usr/bin/env python3
"""Extended deterministic-primality scan of short-repdigit candidate orders.
Uses FLINT fmpz.is_prime (a primality-proving routine), then exact Python modular
exponentiation. Parameter box: b<=64, ell<=12, c<b, r<=12.
"""
import json
from pathlib import Path
from flint import fmpz
from sympy import n_order

seen = set()
hits = []
prime_candidates = 0
max_p = 0
above_old_bound = 0
OLD_BOUND = 6_700_000_000_000_000
for b in range(2, 65):
    for ell in range(2, 13):
        R = (b ** ell - 1) // (b - 1)
        for c in range(1, b):
            d = c * R
            for r in range(1, 13):
                if (d, r) in seen:
                    continue
                seen.add((d, r))
                p = r * d + 1
                max_p = max(max_p, p)
                if not fmpz(p).is_prime():
                    continue
                prime_candidates += 1
                if p > OLD_BOUND:
                    above_old_bound += 1
                if pow(2, d, p * p) == 1:
                    assert pow(2, p - 1, p * p) == 1
                    order = n_order(2, p)
                    assert d % order == 0
                    hits.append({"b": b, "ell": ell, "c": c, "r": r,
                                 "d": d, "p": p, "actual_order": order})
out = {
    "space": {"base_min": 2, "base_max": 64, "length_min": 2,
              "length_max": 12, "digit_c": "1<=c<b", "r_min": 1, "r_max": 12},
    "unique_candidates": len(seen),
    "prime_candidates_proved_by_flint": prime_candidates,
    "prime_candidates_above_6.7e15": above_old_bound,
    "max_candidate_p": max_p,
    "hits": hits,
    "scope_warning": "Only this sparse algebraic family is searched. No generic-prime search bound is implied."
}
Path(__file__).with_name("repdigit_scan_extended_results.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
