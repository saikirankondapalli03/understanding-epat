from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_asyncio_taskgroup():
    import asyncio
    async def f(x):
        return x
    assert asyncio.run(gather_tg([f(1), f(2)])) == [1, 2]
