from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_contextlib_closing():
    class L:
        def __init__(self):
            self.n = 0
        def acquire(self):
            self.n += 1
        def release(self):
            self.n -= 1
    lock = L()
    with acquired(lock) as x:
        assert x is lock and lock.n == 1
    assert lock.n == 0
    try:
        with acquired(lock):
            raise RuntimeError('boom')
    except RuntimeError:
        pass
    assert lock.n == 0
