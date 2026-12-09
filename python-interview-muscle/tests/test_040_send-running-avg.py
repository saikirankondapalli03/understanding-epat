from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_send_running_avg():
    g = running_avg()
    next(g)
    assert g.send(10) == 10
    assert g.send(20) == 15
    assert g.send(30) == 20
