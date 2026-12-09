from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_closure_maker():
    assert make_multiplier(3)(4) == 12
