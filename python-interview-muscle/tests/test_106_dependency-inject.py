from __future__ import annotations
from muscle.solutions.backend import *  # noqa: F403

def test_dependency_inject():
    c = Container()
    c.register('x', lambda: {'v': 1})
    assert c.resolve('x') is c.resolve('x')
