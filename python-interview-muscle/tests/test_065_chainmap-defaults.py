from __future__ import annotations
from muscle.solutions.collections import *  # noqa: F403

def test_chainmap_defaults():
    assert resolve('host', [{'host': 'local'}, {'host': 'prod', 'port': 1}]) == 'local'
    assert resolve('port', [{'host': 'local'}, {'host': 'prod', 'port': 1}]) == 1
