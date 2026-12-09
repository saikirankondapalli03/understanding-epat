from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_decorator_time():
    @timed
    def add(a, b):
        return a + b
    assert add.__name__ == 'add'
    assert add(2, 3) == 5
    assert add.last_elapsed is not None
