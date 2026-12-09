"""
131. nullcontext optional resource
Track: typing-tests | Difficulty: easy

Java trap: Optional AutoCloseable; contextlib.nullcontext.

maybe_open(path_or_none) returns context manager yielding file or None.
"""
from __future__ import annotations

def maybe_open(path_or_none):
    raise NotImplementedError
