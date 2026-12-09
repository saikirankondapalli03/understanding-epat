"""
095. RLock reentrancy
Track: concurrency | Difficulty: easy

Java trap: ReentrantLock; threading.RLock allows same-thread reentry.

class Bank: withdraw uses helper that also needs the lock.
Implement transfer-safe balance with RLock; method .withdraw(n) and internal
._apply(n) both take the lock.
"""
from __future__ import annotations

class Bank:
    def __init__(self, balance):
        raise NotImplementedError
