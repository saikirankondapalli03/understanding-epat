from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_dict_get_default():
    assert nested_name({'user': {'profile': {'name': 'Ada'}}}) == 'Ada'
    assert nested_name({'user': {}}) == 'anonymous'
    assert nested_name({}) == 'anonymous'
    assert nested_name({'user': {'profile': {}}}, default='x') == 'x'
