from __future__ import annotations
from muscle.solutions.iterators import *  # noqa: F403

def test_islice_page():
    assert page(range(10), 3, 1) == [3, 4, 5]
