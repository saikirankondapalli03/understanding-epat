"""
099. Circuit breaker
Track: backend | Difficulty: hard

Java trap: Closed/Open/Half-Open states — implement a minimal version.

CircuitBreaker(fail_max, reset_timeout) wraps calls:
  call(fn, *args, **kwargs)
After fail_max consecutive failures, open and reject with CircuitOpenError
until reset_timeout seconds, then allow one trial (half-open).
"""
from __future__ import annotations

class CircuitOpenError(Exception):
    pass

class CircuitBreaker:
    def __init__(self, fail_max, reset_timeout):
        raise NotImplementedError
