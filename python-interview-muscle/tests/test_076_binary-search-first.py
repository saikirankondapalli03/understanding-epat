from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_binary_search_first():
    assert first_true(0, 10, lambda x: x >= 7) == 7
