from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_softmax():
    r = softmax([1.0, 2.0, 3.0])
    assert abs(sum(r) - 1.0) < 1e-9 and r[2] == max(r)
