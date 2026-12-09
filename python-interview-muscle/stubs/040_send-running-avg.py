"""
040. Generator .send for running average
Track: iterators | Difficulty: hard

Java trap: Coroutines via send() — niche but shows depth beyond for-loops.

running_avg() coroutine: prime with next()/__next__, then send numbers.
After each send, yield the arithmetic mean so far. Send None to stop.
"""
from __future__ import annotations

def running_avg():
    raise NotImplementedError
