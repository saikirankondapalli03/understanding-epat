from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_property_validated():
    t = Temperature(25)
    assert t.celsius == 25
    t.celsius = 0
    try:
        t.celsius = -300
        assert False
    except ValueError:
        pass
