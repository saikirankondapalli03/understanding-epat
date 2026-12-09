from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_lru_cache_fib():
    assert fib(10) == 55 and fib(0) == 0
