from __future__ import annotations
from muscle.solutions.algorithms import *  # noqa: F403

def test_dp_coin_change():
    assert coin_change([1, 2, 5], 11) == 3 and coin_change([2], 3) == -1
