from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_eq_hash_frozen():
    a = UserId('u1')
    b = UserId('u1')
    assert a == b
    assert hash(a) == hash(b)
    d = {a: 10}
    assert d[b] == 10
    try:
        UserId(1)
        assert False
    except TypeError:
        pass
