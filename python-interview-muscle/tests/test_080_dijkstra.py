from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_dijkstra():
    g = {'A': {'B': 1, 'C': 4}, 'B': {'C': 2}, 'C': {}}
    assert dijkstra(g, 'A') == {'A': 0, 'B': 1, 'C': 3}
