from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_asyncio_semaphore():
    import asyncio
    active = 0
    max_active = 0
    async def work(x):
        nonlocal active, max_active
        active += 1
        max_active = max(max_active, active)
        await asyncio.sleep(0.01)
        active -= 1
        return x
    assert asyncio.run(map_limited([1, 2, 3, 4], work, 2)) == [1, 2, 3, 4]
    assert max_active <= 2
