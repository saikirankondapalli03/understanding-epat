"""
004. EAFP parse ints from mixed list
Track: java-rewire | Difficulty: easy

Java trap: Java LBYL with instanceof; Python prefers try/except (EAFP).

Given a list of mixed objects, return a list of ints successfully parsed
via int(x). Skip values that raise ValueError or TypeError. Do not
pre-check types — use EAFP.
"""
from __future__ import annotations

def parse_ints(xs):
    raise NotImplementedError
