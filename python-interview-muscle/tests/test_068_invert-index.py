from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_invert_index():
    assert invert({1: ['a', 'b'], 2: ['b']}) == {'a': [1], 'b': [1, 2]}
