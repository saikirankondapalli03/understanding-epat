from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_cosine_similarity():
    assert abs(cosine([1, 0], [1, 0]) - 1.0) < 1e-9
    assert abs(cosine([1, 0], [0, 1])) < 1e-9
