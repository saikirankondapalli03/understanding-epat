"""
022. Callable object with __call__
Track: data-model | Difficulty: easy

Java trap: Java Function/Supplier interfaces; Python any object can be callable.

Counter() instance: each call increments and returns the new count.
Start at 0; first call returns 1.
"""
from __future__ import annotations

class CounterCall:
    def __call__(self):
        raise NotImplementedError
