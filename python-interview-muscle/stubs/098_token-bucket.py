"""
098. Token bucket rate limiter
Track: backend | Difficulty: hard

Java trap: Rate limiting algorithm every backend interview loves.

TokenBucket(rate, capacity) with allow(tokens=1) -> bool.
Use time.monotonic. Refill continuously based on elapsed time.
"""
from __future__ import annotations

class TokenBucket:
    def __init__(self, rate, capacity):
        raise NotImplementedError
