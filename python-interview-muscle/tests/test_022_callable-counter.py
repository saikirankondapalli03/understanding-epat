from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_callable_counter():
    c = CounterCall()
    assert c() == 1 and c() == 2 and c.count == 2
