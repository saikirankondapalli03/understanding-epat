from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_pipeline_lazy():
    g = pipeline([1, 2, 3, 4])
    assert next(g) == '4'
    assert list(g) == ['16']
