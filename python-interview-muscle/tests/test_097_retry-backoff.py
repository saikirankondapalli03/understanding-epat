from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_retry_backoff():
    assert backoff_schedule(4, base=1, factor=2) == [1, 2, 4, 8]
