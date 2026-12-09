"""
089. asyncio timeout wrapper
Track: concurrency | Difficulty: medium

Java trap: orTimeout; asyncio.wait_for / timeout context.

async with_timeout(coro, seconds) returns result or raises TimeoutError.
"""
from __future__ import annotations

async def with_timeout(coro, seconds):
    raise NotImplementedError
