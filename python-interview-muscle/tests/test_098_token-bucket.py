from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_token_bucket():
    b = TokenBucket(rate=1000, capacity=2)
    assert b.allow() and b.allow() and not b.allow()
