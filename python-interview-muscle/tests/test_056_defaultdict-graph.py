from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_defaultdict_graph():
    assert build_graph([(1, 2), (2, 3)]) == {1: [2], 2: [1, 3], 3: [2]}
