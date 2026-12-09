"""
085. Thread-safe counter
Track: concurrency | Difficulty: medium

Java trap: synchronized / AtomicInteger; threading.Lock.

SafeCounter with .inc() and .value using a Lock.
"""
from __future__ import annotations

class SafeCounter:
    def __init__(self):
        raise NotImplementedError
