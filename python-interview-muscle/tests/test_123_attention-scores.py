from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_attention_scores():
    w = attention([1.0, 0.0], [[1.0, 0.0], [0.0, 1.0]])
    assert w[0] > w[1] and abs(sum(w) - 1) < 1e-9
