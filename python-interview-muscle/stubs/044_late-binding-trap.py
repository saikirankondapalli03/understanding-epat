"""
044. Fix late-binding lambdas
Track: functions | Difficulty: medium

Java trap: Classic Python gotcha: lambdas in loop capture variable, not value.

make_adders(n) should return a list of n functions where funcs[i](x) == x+i.
Fix the late-binding bug (do not use a class).
"""
from __future__ import annotations

def make_adders(n):
    raise NotImplementedError
