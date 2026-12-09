"""
038. Round-robin merge
Track: iterators | Difficulty: hard

Java trap: Fair scheduling across iterators — good concurrency mental model.

Round-robin yield from multiple iterables until all exhausted.
Skip exhausted ones. roundrobin('ABC', 'D', 'EF') -> A D E B F C
"""
from __future__ import annotations

def roundrobin(*iterables):
    raise NotImplementedError
