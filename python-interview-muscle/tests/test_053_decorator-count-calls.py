from __future__ import annotations
from muscle.solutions.functions import *  # noqa: F403

def test_decorator_count_calls():
    @count_calls
    def f(x):
        return x
    f(1); f(2)
    assert f.calls == 2
