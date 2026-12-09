from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_rate_limited_client():
    class L:
        def __init__(self):
            self.n = 0
        def allow(self):
            self.n += 1
            return self.n >= 2
    c = RateLimitedClient(L(), lambda p: 'A:' + p)
    assert c.ask('x') == 'A:x'
