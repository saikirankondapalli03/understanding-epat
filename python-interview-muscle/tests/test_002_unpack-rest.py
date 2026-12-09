from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_unpack_rest():
    assert head_rest_tail([1, 2, 3, 4]) == (1, [2, 3], 4)
    assert head_rest_tail((7, 8)) == (7, [], 8)
    try:
        head_rest_tail([1])
        assert False
    except ValueError:
        pass
