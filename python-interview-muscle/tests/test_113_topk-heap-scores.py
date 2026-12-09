from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_topk_heap_scores():
    assert topk_docs([('a', 1), ('b', 5), ('c', 3)], 2) == ['b', 'c']
