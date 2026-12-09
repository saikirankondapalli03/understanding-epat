from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_mp_cpu_bound():
    assert cpu_map([1, 2, 3]) == [1, 4, 9]
