from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_tuple_swap():
    assert swap(1, 2) == (2, 1)
    assert swap('x', 'y') == ('y', 'x')
