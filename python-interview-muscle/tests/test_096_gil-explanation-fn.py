from __future__ import annotations
from muscle.solutions.concurrency import *  # noqa: F403

def test_gil_explanation_fn():
    assert choose_pool('io') == 'thread' and choose_pool('cpu') == 'process'
