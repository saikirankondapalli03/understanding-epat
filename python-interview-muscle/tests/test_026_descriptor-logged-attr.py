from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_descriptor_logged_attr():
    d = Demo()
    assert d.x == 0
    d.x = 5
    assert d.x == 5 and d._log == [('x', 5)]
