from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_late_binding_trap():
    fs = make_adders(3)
    assert [f(10) for f in fs] == [10, 11, 12]
