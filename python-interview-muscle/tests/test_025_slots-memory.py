from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_slots_memory():
    n = Node(1)
    assert n.value == 1 and n.next is None
    try:
        n.foo = 1
        assert False
    except AttributeError:
        pass
