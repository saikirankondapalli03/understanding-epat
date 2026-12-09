from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_kwargs_merge_config():
    d = {'a': 1, 'b': 2}
    o = {'b': 9, 'c': 3}
    assert merge_config(d, o) == {'a': 1, 'b': 9, 'c': 3}
    assert d == {'a': 1, 'b': 2}
