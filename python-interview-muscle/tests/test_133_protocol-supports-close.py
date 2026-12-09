from __future__ import annotations
from muscle.solutions.typing_tests import *  # noqa: F403

def test_protocol_supports_close():
    class R:
        def __init__(self):
            self.closed = False
        def close(self):
            self.closed = True
    r = R()
    closer(r)
    closer(123)
    assert r.closed is True
