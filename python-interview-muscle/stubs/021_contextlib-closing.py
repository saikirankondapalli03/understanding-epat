"""
021. contextlib.contextmanager generator
Track: data-model | Difficulty: medium

Java trap: Generator-based resource lifecycle is a Python-specific idiom interviewers love.

Write @contextmanager function acquired(lock) that acquires lock (call .acquire()),
yields the lock, and always releases in finally.
"""
from __future__ import annotations

from contextlib import contextmanager

@contextmanager
def acquired(lock):
    raise NotImplementedError
    yield lock
