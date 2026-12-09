from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_dataclass_order():
    assert Version(1, 2, 0) < Version(1, 10, 0)
    assert Version(1, 0, 0) == Version(1, 0, 0)
    xs = [Version(2, 0, 0), Version(1, 9, 9), Version(1, 10, 0)]
    assert sorted(xs)[0] == Version(1, 9, 9)
