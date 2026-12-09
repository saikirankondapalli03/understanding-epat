from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_lru_cache_impl():
    c = LRUCache(2)
    c.put(1, 1); c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1 and c.get(3) == 3
