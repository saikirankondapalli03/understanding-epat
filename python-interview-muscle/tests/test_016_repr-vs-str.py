from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_repr_vs_str():
    p = Point(1, 2)
    assert str(p) == '(1, 2)'
    assert repr(p) == 'Point(1, 2)'
