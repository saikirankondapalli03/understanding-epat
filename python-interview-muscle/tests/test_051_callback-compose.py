from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_callback_compose():
    assert compose(lambda x: x + 1, lambda x: x * 2)(3) == 7
