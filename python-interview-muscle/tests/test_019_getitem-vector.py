from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_getitem_vector():
    v = Vector([10, 20, 30, 40])
    assert len(v) == 4
    assert v[1] == 20
    assert list(v) == [10, 20, 30, 40]
    assert list(v[1:3]) == [20, 30]
    assert isinstance(v[1:3], Vector)
