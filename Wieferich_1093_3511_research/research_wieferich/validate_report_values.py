#!/usr/bin/env python3
"""Assertions for every central numerical identity displayed in report.md."""
import json
from pathlib import Path
from sympy import n_order

for p, d, c, u, d3 in [
    (1093, 364, 891, 487, 397852),
    (3511, 1755, 1781, 51, 6161805),
]:
    r = (p - 1) // d
    assert n_order(2, p) == n_order(2, p * p) == d
    assert n_order(2, p ** 3) == d3 == p * d
    assert pow(2, d, p * p) == 1
    assert pow(2, d, p ** 3) == 1 + c * p * p
    assert pow(2, p - 1, p ** 3) == 1 + u * p * p
    assert (r * c - u) % p == 0
    assert (2 ** (p - 1) - 1) % (p * p) == 0
    assert (2 ** (p - 1) - 1) % (p ** 3) != 0

for d, p, branches in [
    (364, 1093, [(2, 1194648), (7, 145396), (13, 834080)]),
    (1755, 3511, [(3, 994369), (5, 5671843), (13, 1063921)]),
]:
    for q, residue in branches:
        assert pow(2, d // q, p * p) == residue != 1

L = 49140
P = 1093 * 3511
assert P == 3837523 and P * P == 14726582775529
assert L == 45 * 1092 == 14 * 3510 == 135 * 364 == 28 * 1755
assert pow(2, L, P * P) == 1
assert 364 == (3 ** 6 - 1) // 2 == 4 * (9 ** 2 + 9 + 1)
assert 1093 == (3 ** 7 - 1) // 2
assert 1755 == 3 * (8 ** 3 + 8 ** 2 + 8 + 1)
assert 1092 == 4 * (16 ** 2 + 16 + 1)
assert 3510 == 6 * (8 ** 3 + 8 ** 2 + 8 + 1)
assert 3 ** 7 == 2 * 1093 + 1
assert 3 * 2 ** 13 == 7 * 3511 - 1
assert 3 ** 19 - 1093 == 331034 * 3511
assert pow(3, 1092, 1093 ** 2) == 1 + 312 * 1093
assert pow(3, 3510, 3511 ** 2) == 1 + 7 * 3511
assert pow(1093, 3510, 3511 ** 2) == 1 - 3511 + 3511 ** 2 == 12323611
assert n_order(3, 1093) == 7 and n_order(3, 1093 ** 2) == 7 * 1093
assert n_order(3, 3511) == n_order(1093, 3511) == 270
assert n_order(3, 3511 ** 2) == n_order(1093, 3511 ** 2) == 270 * 3511

scan = json.loads(Path(__file__).with_name("repdigit_scan_extended_results.json").read_text())
assert scan["unique_candidates"] == 253248
assert scan["prime_candidates_proved_by_flint"] == 28358
assert scan["prime_candidates_above_6.7e15"] == 4256
assert scan["max_candidate_p"] == 56668397794435742564341
assert {h["p"] for h in scan["hits"]} == {1093, 3511}
assert len(scan["hits"]) == 4
print("All central report values and numerical certificates verified.")
