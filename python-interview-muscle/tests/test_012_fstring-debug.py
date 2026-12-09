from __future__ import annotations
from muscle.solutions.java_rewire import *  # noqa: F403

def test_fstring_debug():
    assert debug_score('Ada', 99) == "name='Ada' score=99"
