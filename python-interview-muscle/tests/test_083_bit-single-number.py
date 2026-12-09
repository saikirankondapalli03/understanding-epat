from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_bit_single_number():
    assert single_number([4, 1, 2, 1, 2]) == 4
