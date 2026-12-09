from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_deque_maxlen_log():
    log = RollingLog(2)
    log.add(1); log.add(2); log.add(3)
    assert log.items() == [2, 3]
