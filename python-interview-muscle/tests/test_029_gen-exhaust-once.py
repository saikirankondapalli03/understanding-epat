from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_gen_exhaust_once():
    assert sum_twice([1, 2, 3]) == (6, 6)
    assert sum_twice(x for x in [1, 2, 3]) == (6, 0)
