from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_set_ops_index():
    r = tag_report(['a', 'b'], ['b', 'c'])
    assert r['missing'] == {'a'} and r['extra'] == {'c'} and r['ok'] is False
