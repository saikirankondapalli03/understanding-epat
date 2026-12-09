from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_asyncio_queue_workers():
    import asyncio
    async def h(x):
        return x + 1
    assert asyncio.run(process([3, 1, 2], 2, h)) == [2, 3, 4]
