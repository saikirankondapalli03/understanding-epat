from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_asyncio_timeout():
    import asyncio
    async def slow():
        await asyncio.sleep(1)
        return 1
    try:
        asyncio.run(with_timeout(slow(), 0.01))
        assert False
    except asyncio.TimeoutError:
        pass
