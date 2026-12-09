"""
016. Point with __repr__ and __str__
Track: data-model | Difficulty: easy

Java trap: Java toString serves both; Python splits debug (__repr__) vs human (__str__).

Implement class Point(x, y) with:
  str(p) -> '(x, y)'
  repr(p) -> 'Point(x, y)' with values.
"""
from __future__ import annotations

class Point:
    def __init__(self, x, y):
        raise NotImplementedError
