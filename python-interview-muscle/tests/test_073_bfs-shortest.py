from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_bfs_shortest():
    g = {1: [2, 3], 2: [4], 3: [4], 4: []}
    assert shortest(g, 1, 4) == 2
    assert shortest(g, 4, 1) == -1
