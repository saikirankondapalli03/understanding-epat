from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_mutable_default():
    assert append_item(1) == [1]
    assert append_item(2) == [2]
    b = []
    append_item(1, b)
    append_item(2, b)
    assert b == [1, 2]
