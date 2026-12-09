"""
020. Context manager timer
Track: data-model | Difficulty: medium

Java trap: Java AutoCloseable; Python __enter__/__exit__ or contextlib.

Timer context manager. On exit, set .elapsed to seconds (float) spent inside.
Use time.perf_counter. Suppress nothing.
"""
from __future__ import annotations

class Timer:
    def __enter__(self):
        raise NotImplementedError
