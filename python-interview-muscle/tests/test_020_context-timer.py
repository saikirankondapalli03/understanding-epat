from __future__ import annotations
from muscle.solutions.data_model import *  # noqa: F403

def test_context_timer():
    import time
    with Timer() as t:
        time.sleep(0.01)
    assert t.elapsed is not None and t.elapsed >= 0.005
