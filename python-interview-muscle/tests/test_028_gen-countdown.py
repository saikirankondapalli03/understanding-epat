from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_gen_countdown():
    assert list(countdown(3)) == [3, 2, 1] and list(countdown(0)) == []
