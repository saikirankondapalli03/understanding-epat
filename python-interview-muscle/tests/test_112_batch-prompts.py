from __future__ import annotations
from muscle.solutions.ai_python import *  # noqa: F403

def test_batch_prompts():
    assert list(batch_texts(['a', 'b', 'c'], 2)) == [['a', 'b'], ['c']]
