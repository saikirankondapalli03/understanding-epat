"""
094. TaskGroup structured concurrency
Track: concurrency | Difficulty: medium

Java trap: Structured concurrency — TaskGroup cancels siblings on failure (3.11+).

async gather_tg(coros) runs coroutines in asyncio.TaskGroup and returns
list of results in input order. If TaskGroup unavailable, fall back to gather.
"""
from __future__ import annotations

async def gather_tg(coros):
    raise NotImplementedError
