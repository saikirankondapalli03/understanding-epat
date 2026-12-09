from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_eafp_parse_int():
    assert parse_ints(['1', 2, 'x', None, 3.9, {}, '4']) == [1, 2, 3, 4]
