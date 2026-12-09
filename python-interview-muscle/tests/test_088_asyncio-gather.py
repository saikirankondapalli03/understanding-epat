from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_asyncio_gather():
    import asyncio
    async def fetch(i):
        await asyncio.sleep(0)
        return i * 2
    assert asyncio.run(parallel_fetch([1, 2, 3], fetch)) == [2, 4, 6]
