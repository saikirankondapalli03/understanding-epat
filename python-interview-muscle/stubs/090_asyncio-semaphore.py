"""
090. Semaphore rate limit
Track: concurrency | Difficulty: medium

Java trap: Limit concurrency for outbound API calls.

async map_limited(xs, coro_fn, limit) runs at most limit tasks at once,
preserves order of results.
"""
from __future__ import annotations

async def map_limited(xs, coro_fn, limit):
    raise NotImplementedError
