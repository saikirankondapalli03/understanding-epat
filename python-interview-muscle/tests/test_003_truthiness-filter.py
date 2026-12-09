from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_truthiness_filter():
    assert keep_truthy([0, 1, '', 'a', [], [1], None, False, True]) == [1, 'a', [1], True]
