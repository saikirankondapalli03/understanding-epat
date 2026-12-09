"""
088. asyncio.gather fan-out
Track: concurrency | Difficulty: medium

Java trap: CompletableFuture.allOf; asyncio.gather.

async def parallel_fetch(ids, fetch_coro) -> list results in same order.
fetch_coro(id) is an async callable. Use asyncio.gather.
"""
from __future__ import annotations

async def parallel_fetch(ids, fetch_coro):
    raise NotImplementedError
