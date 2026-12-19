#!/usr/bin/env python3
"""Exact, reproducible arithmetic exploration for the two known base-2 Wieferich primes.
All modular tests use Python integers; no floating point or probabilistic primality test
is used for the reported congruences. SymPy n_order is cross-checked by explicit prime-
divisor reduction certificates.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from sympy import factorint, n_order

OUT = Path(__file__).with_name("results.json")


def vp_int(n: int, p: int) -> int:
    assert n != 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vp_fraction(x: Fraction, p: int) -> int:
    return vp_int(x.numerator, p) - vp_int(x.denominator, p)


def harmonic(n: int) -> Fraction:
    return sum((Fraction(1, k) for k in range(1, n + 1)), Fraction(0))


def digits(n: int, b: int) -> list[int]:
    assert n >= 0 and b >= 2
    if n == 0:
        return [0]
    ans = []
    while n:
        n, r = divmod(n, b)
        ans.append(r)
    return ans[::-1]


def digit_string(n: int, b: int) -> str:
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(chars[d] for d in digits(n, b))


def order_certificate(a: int, m: int, d: int) -> dict:
    """Check a^d=1 and a^(d/q)!=1 for every prime q|d."""
    assert pow(a, d, m) == 1
    branches = {}
    for q in factorint(d):
        residue = pow(a, d // q, m)
        assert residue != 1
        branches[str(q)] = {"exponent": d // q, "residue": residue}
    return {"modulus": m, "order": d, "prime_divisor_branches": branches}


def fermat_quotient_residue(a: int, p: int) -> int:
    """Return ((a^(p-1)-1)/p) mod p from arithmetic modulo p^2."""
    r = pow(a, p - 1, p * p)
    assert (r - 1) % p == 0
    return ((r - 1) // p) % p


def p_coefficient(a: int, d: int, p: int) -> int:
    """Return c mod p where a^d = 1+c*p^2 (mod p^3)."""
    r = pow(a, d, p ** 3)
    assert (r - 1) % (p * p) == 0
    return ((r - 1) // (p * p)) % p


def repunit_representations(n: int, max_len: int = 32) -> list[dict]:
    found = []
    for length in range(3, max_len + 1):
        for b in range(2, n):
            # Early bounds avoid constructing unnecessary large integers.
            if b ** (length - 1) > (n - 1) * (b - 1) + 1:
                break
            if (b ** length - 1) == n * (b - 1):
                found.append({"base": b, "length": length})
    return found


def main() -> None:
    result: dict = {"primes": {}, "joint": {}, "cross_base": {}}
    orders = {}
    for p, expected_d in [(1093, 364), (3511, 1755)]:
        assert factorint(p) == {p: 1}
        d = n_order(2, p)
        assert d == expected_d
        d2 = n_order(2, p * p)
        d3 = n_order(2, p ** 3)
        assert d2 == d and d3 == p * d
        assert pow(2, p - 1, p * p) == 1
        assert pow(2, p - 1, p ** 3) != 1
        assert pow(2, d, p * p) == 1
        assert pow(2, d, p ** 3) != 1

        flt_depth = vp_int(2 ** (p - 1) - 1, p)
        order_depth = vp_int(2 ** d - 1, p)
        assert flt_depth == order_depth == 2

        r = (p - 1) // d
        c = p_coefficient(2, d, p)
        u = p_coefficient(2, p - 1, p)
        assert (r * c - u) % p == 0

        m = (p - 1) // 2
        Hm = harmonic(m)
        assert vp_fraction(Hm, p) == 1
        assert Hm.denominator % p != 0
        # Since 1 || H_m, its p-free part gives the next p-adic digit of H_m.
        high_state = ((Hm.numerator // p) * pow(Hm.denominator, -1, p)) % p
        harmonic_bridge = (-2 * u - high_state) % p
        assert harmonic_bridge == 0

        J = []
        h = 0
        for n in range(1, (p - 4) // 2 + 1):
            h = (h + pow(n, -1, p)) % p
            if n >= 2 and h == 0:
                J.append(n)

        entry = {
            "p": p,
            "p_minus_1_factorization": {str(k): v for k, v in factorint(p - 1).items()},
            "order_factorization": {str(k): v for k, v in factorint(d).items()},
            "order_mod_p_p2_p3": [d, d2, d3],
            "index_r_(p_minus_1_over_d)": r,
            "order_certificate_mod_p": order_certificate(2, p, d),
            "order_certificate_mod_p2": order_certificate(2, p * p, d),
            "exact_p_adic_depth_at_d_and_p_minus_1": [order_depth, flt_depth],
            "coefficient_c_mod_p_for_2^d": c,
            "coefficient_u_mod_p_for_2^(p-1)": u,
            "u_equals_r_c_mod_p": True,
            "m_(p_minus_1_over_2)": m,
            "H_m_p_adic_valuation": vp_fraction(Hm, p),
            "H_m_over_p_mod_p": high_state,
            "minus_half_H_m_over_p_mod_p": (-high_state * pow(2, -1, p)) % p,
            "J_half_interval_mod_p": J,
            "representations": {
                "p_binary": digit_string(p, 2),
                "p_minus_1_binary": digit_string(p - 1, 2),
                "p_minus_1_base4": digit_string(p - 1, 4),
                "p_minus_1_base8": digit_string(p - 1, 8),
                "p_minus_1_base16": digit_string(p - 1, 16),
                "d_binary": digit_string(d, 2),
                "d_base8": digit_string(d, 8),
                "d_base9": digit_string(d, 9),
                "p_base3": digit_string(p, 3),
            },
            "repunit_representations_of_p": repunit_representations(p, max_len=12),
            "fermat_quotient_base2_mod_p": fermat_quotient_residue(2, p),
            "fermat_quotient_base3_mod_p": fermat_quotient_residue(3, p),
            "fermat_quotient_base4_mod_p": fermat_quotient_residue(4, p),
            "fermat_quotient_base8_mod_p": fermat_quotient_residue(8, p),
            "order_of_3_mod_p": n_order(3, p),
            "v_p_3^(p_minus_1)_minus_1": vp_int(3 ** (p - 1) - 1, p),
        }
        assert entry["minus_half_H_m_over_p_mod_p"] == u
        result["primes"][str(p)] = entry
        orders[p] = d

    p1, p2 = 1093, 3511
    d1, d2 = orders[p1], orders[p2]
    L = math.lcm(d1, d2)
    assert L == math.lcm(p1 - 1, p2 - 1) == 49140
    assert pow(2, L, p1 * p1) == pow(2, L, p2 * p2) == 1
    assert pow(2, L, (p1 * p2) ** 2) == 1
    result["joint"] = {
        "gcd_p_minus_1": math.gcd(p1 - 1, p2 - 1),
        "p1_minus_1_over_gcd": (p1 - 1) // math.gcd(p1 - 1, p2 - 1),
        "p2_minus_1_over_gcd": (p2 - 1) // math.gcd(p1 - 1, p2 - 1),
        "difference_p2_minus_p1": p2 - p1,
        "L_lcm_orders": L,
        "L_over_p1_minus_1": L // (p1 - 1),
        "L_over_p2_minus_1": L // (p2 - 1),
        "L_over_d1": L // d1,
        "L_over_d2": L // d2,
        "product_of_primes": p1 * p2,
        "L_coefficient_mod_p1": p_coefficient(2, L, p1),
        "L_coefficient_mod_p2": p_coefficient(2, L, p2),
        "squarefree_primorial_square_divides_2^L_minus_1": (p1 * p2) ** 2,
        "exact_divisibility_check": (2 ** L - 1) % (p1 * p2) ** 2 == 0,
    }

    result["cross_base"] = {
        "q_1093(3511)_mod_1093": fermat_quotient_residue(3511, 1093),
        "q_3511(1093)_mod_3511": fermat_quotient_residue(1093, 3511),
        "1093_repunit_identity_3^7_minus_1": 3 ** 7 - 1,
        "vp_1093_of_3^7_minus_1": vp_int(3 ** 7 - 1, 1093),
        "vp_3511_of_3^7_minus_1": vp_int(3 ** 7 - 1, 3511),
    }
    for p in (1093, 3511):
        assert fermat_quotient_residue(6, p) == (
            fermat_quotient_residue(2, p) + fermat_quotient_residue(3, p)
        ) % p

    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
