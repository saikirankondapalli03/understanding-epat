from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_enumerate_pairs():
    assert label_items(['a', 'b'], start=1) == ['1:a', '2:b']
    assert label_items([]) == []
