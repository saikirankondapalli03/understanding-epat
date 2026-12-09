"""
041. iter(callable, sentinel)
Track: iterators | Difficulty: medium

Java trap: Two-arg iter is underused and very Pythonic for readers.

drain_reader(read_fn, sentinel='') collects read_fn() results until sentinel.
Use iter(read_fn, sentinel).
"""
from __future__ import annotations

def drain_reader(read_fn, sentinel=''):
    raise NotImplementedError
