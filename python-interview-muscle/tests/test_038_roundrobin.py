from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_roundrobin():
    assert ''.join(roundrobin('ABC', 'D', 'EF')) == 'ADEBFC'
