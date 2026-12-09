from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_dict_merge_deep():
    a = {'x': 1, 'y': {'a': 1, 'b': 2}}
    b = {'y': {'b': 9, 'c': 3}, 'z': 5}
    assert deep_merge(a, b) == {'x': 1, 'y': {'a': 1, 'b': 9, 'c': 3}, 'z': 5}
    assert a['y']['b'] == 2
