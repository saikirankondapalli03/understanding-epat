from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_iter_with_sentinel():
    chunks = iter(['ab', 'cd', ''])
    assert drain_reader(lambda: next(chunks), '') == ['ab', 'cd']
