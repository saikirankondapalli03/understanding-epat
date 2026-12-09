from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_union_find():
    d = DSU(5)
    assert d.union(0, 1) is True
    assert d.union(1, 2) is True
    assert d.union(0, 2) is False
    assert d.connected(0, 2) and not d.connected(0, 3)
