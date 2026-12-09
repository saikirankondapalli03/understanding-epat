from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_transpose_rows():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
