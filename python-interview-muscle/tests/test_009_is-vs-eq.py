from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_is_vs_eq():
    x = [1]
    y = [1]
    assert compare_pair(x, y) == (True, False)
    assert compare_pair(x, x) == (True, True)
    assert compare_pair(None, None) == (True, True)
