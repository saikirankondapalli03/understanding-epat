from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_embedding_lookup():
    table = {1: [1.0, 0.0], 2: [0.0, 1.0]}
    assert mean_pool(table, [1, 2]) == [0.5, 0.5]
