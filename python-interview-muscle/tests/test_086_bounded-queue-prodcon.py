from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_bounded_queue_prodcon():
    assert run_pipeline([3, 1, 2], 2, lambda x: x * 10) == [10, 20, 30]
